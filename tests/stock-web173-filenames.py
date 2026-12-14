"""Bounded stock232 raw-space OPENURL regression; task-owned generated media only."""
import argparse
import importlib.util
import json
import time
from pathlib import Path
from urllib.parse import urlencode
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('commission', ROOT / 'scripts/commission-mobile.py')
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
cfg = C.configuration()
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--expect-parser-error', action='store_true')
p.add_argument('--expected-version', required=True)
a = p.parse_args()
out = ROOT / '../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-174'
fixture = json.loads((out / 'fixture.json').read_text())
assert fixture['path'] == '/var/media/OpenSageTV_Vibe_Tests/WEB-174 The Aftermath + Test.ts'
report = {'passed': False, 'expectParserError': a.expect_parser_error, 'rows': [],
          'source': fixture, 'generatedFixture': True, 'physicalPhone': False}

def mcp(action, **values):
    return C.request(cfg, '/v1/control', dict(action=action, **values), mcp=True)

def idle():
    state = C.activity(cfg)
    assert state.get('safeToRestart'), 'Preserve recordings and other clients'
    return state

def wait_idle():
    until = time.monotonic() + 90
    while time.monotonic() < until:
        state = C.activity(cfg)
        if state.get('safeToRestart'):
            return state
        time.sleep(.5)
    raise RuntimeError('Owned UI cleanup did not become independently idle')

def sample(page):
    return page.evaluate("""()=>({time:videoPlane.currentTime,
      frames:videoPlane.getVideoPlaybackQuality().totalVideoFrames,
      width:videoPlane.videoWidth,paused:videoPlane.paused,error:videoPlane.error?.code||null,
      source:videoPlane.currentSrc,notice:osdMessage.textContent+' | '+stats.textContent})""")

try:
    report['before'] = idle()
    assert C.request(cfg, '/SageTVWebPlayer/api/health')['version'] == a.expected_version
    source = mcp('media.resolve_exact_path', path=fixture['path'])
    assert source['mediaFileId'] == fixture['mediaFileId'], 'Task source identity changed'
    with sync_playwright() as pw:
        rows = [('chromium', 'mpegts')] if a.expect_parser_error else [('chromium', 'mpegts'), ('webkit', 'hls')]
        for index, (engine, transport) in enumerate(rows):
            idle()
            browser = getattr(pw, engine).launch(headless=True, **(
                {'executable_path': '/usr/local/bin/vibe-chromium', 'args': ['--no-sandbox']}
                if engine == 'chromium' else {}))
            context = browser.new_context(service_workers='block',
                http_credentials={'username': cfg['web_username'], 'password': cfg['web_password']})
            identity = 'da17400000' + str(index) + ('0' if a.expect_parser_error else '1')
            owned = []
            row = {'engine': engine, 'requestedTransport': transport, 'passed': False}
            report['rows'].append(row)
            page = context.new_page()
            def observed(response):
                if '/api/miniclient' not in response.url or response.request.method != 'POST':
                    return
                try:
                    value = response.json()
                    if value.get('clientId', '').replace(':', '').lower() == identity and value.get('session'):
                        if value['session'] not in owned:
                            owned.append(value['session'])
                except Exception:
                    pass
            page.on('response', observed)
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            def api(action, **values):
                return C.request(cfg, '/SageTVWebPlayer/api/miniclient', dict(action=action, session=owned[-1], **values))
            def wait(test, label, seconds=60):
                until = time.monotonic() + seconds
                while time.monotonic() < until:
                    if test():
                        return
                    page.wait_for_timeout(200)
                raise RuntimeError('Timed out: ' + label)
            try:
                profile = dict(player=transport, videoMode='transcode', encoder='software',
                               videoKbps=1200, resolution='480', deinterlace='on', captions='off')
                page.add_init_script("localStorage.setItem('sagetvWebMiniClientId'," + json.dumps(identity.upper()) +
                    ");localStorage.setItem('sagetvWebStreaming.v1'," + json.dumps(json.dumps(profile)) + ");")
                page.goto(cfg['web_base_url'] + '/SageTVWebPlayer/miniclient.html', wait_until='domcontentloaded')
                wait(lambda: owned and api('status').get('connection', {}).get('startupEvents', {}).get('firstFrameCompleted'), 'native UI')
                assert mcp('media.watch', context=identity, media_id=fixture['mediaFileId'], wait_ms=0)['accepted']
                if a.expect_parser_error:
                    wait(lambda: 'Illegal character in path at index' in sample(page)['notice'], 'original raw-space rejection', 30)
                    row['originalError'] = sample(page)['notice']
                    assert 'WEB-174 The Aftermath + Test.ts' in row['originalError']
                else:
                    def moving():
                        if page.locator('#autoplayBtn').is_visible():
                            page.locator('#autoplayBtn').click()
                        v = sample(page)
                        return v['time'] > 1 and v['frames'] > 15 and v['width'] > 0 and not v['paused'] and not v['error']
                    wait(moving, 'actual decoded spaced-path source', 90)
                    start = sample(page)
                    page.wait_for_timeout(35000)
                    end = sample(page)
                    assert end['source'] == start['source'] and end['time'] > start['time'] + 30
                    assert end['frames'] > start['frames'] + 100 and not end['paused'] and not end['error']
                    row.update(before=start, after35Seconds=end)
                    assert 'actual ' + transport in end['notice'], 'Negotiated transport differs'
                    row['actualTransport'] = transport
                    # Production controls own browser Pause as well as the
                    # native command. A raw native command ACK proves neither.
                    page.evaluate("()=>document.getElementById('nav_media_pause').click()")
                    wait(lambda: sample(page)['paused'], 'Pause', 15)
                    page.evaluate("()=>document.getElementById('nav_media_play').click()")
                    paused_time = sample(page)['time']
                    wait(lambda: not sample(page)['paused'] and sample(page)['time'] > paused_time + .5, 'resume', 20)
                    assert not errors, errors
                row['passed'] = True
            except Exception as failure:
                row['failure'] = str(failure)
                row['lastSample'] = sample(page)
                if owned:
                    row['lastStatus'] = api('status')
                page.screenshot(path=str(out / ('parser-baseline-failure.png' if a.expect_parser_error else engine + '-failure.png')))
                raise
            finally:
                for session in owned:
                    C.request(cfg, '/SageTVWebPlayer/api/miniclient', dict(action='stop', session=session))
                context.close()
                browser.close()
                row['cleanup'] = wait_idle()
            print('PASS ' + engine + ' ' + ('original parser failure' if a.expect_parser_error else 'spaced-path playback35s/Pause/resume'), flush=True)
    report['after'] = idle()
    report['passed'] = True
finally:
    (out / ('installed-before.json' if a.expect_parser_error else 'installed-after.json')).write_text(json.dumps(report, indent=2) + '\n')
