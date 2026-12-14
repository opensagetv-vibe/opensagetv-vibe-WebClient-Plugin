"""Installed stock232 MiniClient startup; no recording/encoder or physical-phone claim."""
import importlib.util
import json
import re
import time
import zipfile
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('commission', ROOT / 'scripts/commission-mobile.py')
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
cfg = C.configuration()
out = ROOT / '../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-170'
out.mkdir(parents=True, exist_ok=True)
report = {'passed': False, 'realStock232': True, 'physicalPhone': False, 'rows': []}

def idle():
    state = C.activity(cfg)
    if not state.get('safeToRestart'):
        raise RuntimeError('Recording/client activity prevents this isolated startup gate')
    return state

def wait_idle():
    deadline = time.monotonic() + 90
    while time.monotonic() < deadline:
        state = C.activity(cfg)
        if state.get('safeToRestart'):
            return state
        time.sleep(.5)
    raise RuntimeError('Owned UI cleanup not independently idle')

try:
    report['before'] = idle()
    report['health'] = C.request(cfg, '/SageTVWebPlayer/api/health')
    if report['health'].get('version') != (ROOT / 'VERSION').read_text().strip():
        raise RuntimeError('Candidate runtime is not loaded')
    with sync_playwright() as pw:
        for engine in ('chromium', 'webkit'):
            browser = getattr(pw, engine).launch(headless=True, **(
                {'executable_path': '/usr/local/bin/vibe-chromium', 'args': ['--no-sandbox']}
                if engine == 'chromium' else {}))
            try:
                for index, target in enumerate(('', cfg['address'] + ':31099')):
                    idle()
                    context = browser.new_context(service_workers='block', accept_downloads=True,
                        http_credentials={'username': cfg['web_username'], 'password': cfg['web_password']})
                    identity = 'DA17000000' + ('1' if engine == 'chromium' else '2') + str(index)
                    owned = []
                    row = {'engine': engine, 'selectedServer': target, 'passed': False}
                    report['rows'].append(row)
                    try:
                        page = context.new_page()
                        errors = []
                        page.on('pageerror', lambda error: errors.append(str(error)[:200]))
                        def observed(response):
                            parsed = urlparse(response.url)
                            if not parsed.path.endswith('/api/miniclient') or response.request.method != 'POST':
                                return
                            if parse_qs(parsed.query).get('action') != ['start']:
                                return
                            reply = response.json()
                            if reply.get('clientId', '').replace(':', '').upper() == identity:
                                owned.append(reply['session'])
                                row['start'] = {key: reply.get(key) for key in ('session', 'server', 'clientId', 'alive')}
                        page.on('response', observed)
                        page.add_init_script("localStorage.setItem('sagetvWebMiniClientId'," + json.dumps(identity) + ");localStorage.setItem('sagetvWebMiniClientSettings.v1',JSON.stringify({showStatsInfo:true,renderOnly:false}));")
                        query = {'ui': '1280x720'}
                        if target:
                            query['server'] = target
                        page.goto(cfg['web_base_url'].rstrip('/') + '/SageTVWebPlayer/miniclient.html?' + urlencode(query), wait_until='domcontentloaded')
                        page.wait_for_function("()=>{const m=stats.textContent.match(/Frames (\\d+)/);return m&&Number(m[1])>0}", timeout=30000)
                        if not owned:
                            raise RuntimeError('No observed startup session')
                        status = C.request(cfg, '/SageTVWebPlayer/api/miniclient?action=status&session=' + owned[-1])
                        expected = target or '127.0.0.1:31099'
                        if status.get('server') != expected or not status.get('alive'):
                            raise RuntimeError('Actual endpoint differs from requested/default destination')
                        row['actualServer'] = status['server']
                        initial_frames = int(re.search(r'Frames (\d+)', page.locator('#stats').text_content())[1])
                        page.locator('#stage').focus()
                        page.keyboard.press('ArrowDown')
                        page.keyboard.press('ArrowUp')
                        page.wait_for_function("n=>Number(stats.textContent.match(/Frames (\\d+)/)?.[1]||0)>n", arg=initial_frames, timeout=10000)
                        page.locator('#settingsToggle').click()
                        page.locator('#settings-tab-diagnostics').click()
                        with page.expect_download(timeout=30000) as download:
                            page.locator('#downloadReport').click()
                        diagnostic = out / (engine + '-' + ('explicit' if target else 'default') + '-diagnostics.zip')
                        download.value.save_as(str(diagnostic))
                        with zipfile.ZipFile(diagnostic) as archive:
                            snapshot = json.loads(archive.read('report.json'))['browser']
                        if snapshot['nativeSession'] != owned[-1] or snapshot['ui']['frame'] <= initial_frames:
                            raise RuntimeError('Diagnostic frame/session custody mismatch')
                        row.update(renderedFrames=snapshot['ui']['frame'],
                                   presentedFrames=snapshot['ui']['renderPerformance']['presentedFrames'],
                                   inputAcknowledgements=snapshot['ui']['renderPerformance']['inputAcks'])
                        if errors:
                            raise RuntimeError('Browser script errors: ' + repr(errors))
                        row['passed'] = True
                    finally:
                        for session in owned:
                            C.request(cfg, '/SageTVWebPlayer/api/miniclient', {'action': 'stop', 'session': session})
                        context.close()
                        row['after'] = wait_idle()
                        (out / 'installed-startup.json').write_text(json.dumps(report, indent=2) + '\n')
                    print(json.dumps(row), flush=True)
            finally:
                browser.close()
    # Exercise the actual installed error response without guessing a remote cause
    # or allowing an explicit hostname failure to select another server.
    try:
        C.request(cfg, '/SageTVWebPlayer/api/miniclient', {'action': 'start', 'server': 'web170-unresolvable.invalid', 'clientId': 'DA17000000FF'})
        raise AssertionError('Unresolvable explicit hostname unexpectedly connected')
    except RuntimeError as error:
        text = str(error)
        if not all(part in text for part in ('UnknownHostException', 'web170-unresolvable.invalid:31099', 'media handshake')):
            raise
        report['installedDnsError'] = text
    report['after'] = wait_idle()
    report['passed'] = True
finally:
    (out / 'installed-startup.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'passed': report['passed'], 'rows': len(report['rows']), 'report': str(out / 'installed-startup.json')}), flush=True)
