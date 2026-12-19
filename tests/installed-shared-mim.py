#!/usr/bin/env python3
"""Physical-server Chromium/WebKit shared-MIM route check (not an iPhone pass)."""
import importlib.util
import argparse
import json
import re
import sys
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('commission', ROOT / 'scripts/commission-mobile.py')
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
cfg = C.configuration('vibe')
parser = argparse.ArgumentParser()
parser.add_argument('--fallback', action='store_true', help='exercise the existing Web producer')
parser.add_argument('--caption-fallback', action='store_true',
                    help='retain the existing Web producer for selected 608 captions')
parser.add_argument('--adaptive-fallback', action='store_true',
                    help='retain the existing Web producer for adaptive quality')
parser.add_argument('--provider-disabled', action='store_true',
                    help='temporarily disable only the optional MIM plugin through stock lifecycle APIs')
parser.add_argument('--record-current-channel', default='',
                    help='own one bounded test recording on this server for the growing fallback gate')
parser.add_argument('--multi-media-id', type=int, default=0,
                    help='use one existing completed multi-segment SageTV MediaFile')
parser.add_argument('--audio-track', type=int, default=-1)
parser.add_argument('--engine', choices=['chromium', 'webkit', 'both'], default='both')
parser.add_argument('--transport', choices=['hls', 'mpegts', 'websocket'], default='hls')
parser.add_argument('--auto-processing', action='store_true',
                    help='use ordinary Auto video/audio choices with selected delivery')
parser.add_argument('--near-eof', action='store_true',
                    help='use the bounded 900-second fixture and verify final TS delivery')
parser.add_argument('--benchmark-label', default='',
                    help='save first-picture and presented-seek timing in a separate named result')
parser.add_argument('--benchmark-fixture', action='store_true',
                    help='use the completed 900-second stock232 fixture for a cross-client benchmark')
parser.add_argument('--benchmark-seek-ms', type=int, default=15000,
                    help='file-relative target for a named benchmark (default: 15000)')
args = parser.parse_args()
if args.near_eof and (args.transport != 'mpegts' or args.audio_track != -1 or args.fallback or args.caption_fallback or args.adaptive_fallback or args.provider_disabled):
    parser.error('near-EOF requires continuous MPEG-TS without fallback/audio override')
if args.adaptive_fallback and args.transport != 'hls':
    parser.error('adaptive quality is qualified with HLS transport')
if args.record_current_channel and (args.near_eof or args.provider_disabled or args.fallback or args.caption_fallback or args.adaptive_fallback):
    parser.error('growing recording is an independent fallback gate')
if args.multi_media_id and (args.near_eof or args.record_current_channel or args.provider_disabled):
    parser.error('multi-segment source is an independent fallback gate')
if args.benchmark_label and not re.fullmatch(r'[A-Za-z0-9_-]{1,40}', args.benchmark_label):
    parser.error('benchmark label must be 1-40 letters, digits, underscores or hyphens')
if (args.benchmark_fixture or args.benchmark_seek_ms != 15000) and not args.benchmark_label:
    parser.error('fixture and seek overrides require a named benchmark')
if args.benchmark_fixture and args.near_eof:
    parser.error('fixture benchmark is separate from near-EOF qualification')
if not 5000 <= args.benchmark_seek_ms <= 300000:
    parser.error('benchmark seek target must be between 5000 and 300000 ms')
identity = 'da92a86446be'
fixture_media_id = 20893 if args.near_eof or args.benchmark_fixture else 233709
result = {'engines': [], 'passed': False, 'physicalIphone': False,
          'expectedInputMode': 'sage-mediaserver-pipe' if args.record_current_channel else
          'direct-file' if args.fallback or args.caption_fallback or args.adaptive_fallback or args.provider_disabled or args.multi_media_id else 'shared-mim-direct',
          'audioTrack': args.audio_track, 'transport': args.transport,
          'nearEof': args.near_eof}
owned = None
record_job = None


def mcp(action, **fields):
    return C.request(cfg, '/v1/control', {'action': action, **fields}, mcp=True)


def retire():
    global owned
    if owned:
        token = owned
        owned = None
        try:
            C.request(cfg, '/SageTVWebPlayer/api/miniclient',
                      {'action': 'stop', 'session': token})
        except RuntimeError as error:
            # Browser unload may retire its own session before this redundant
            # cleanup request. Verify independent activity after the browser.
            if not str(error).startswith('HTTP 404:'):
                raise


try:
    if not C.activity(cfg).get('safeToRestart'):
        raise RuntimeError('Stock .232 has active recording/client work')
    media_id = fixture_media_id
    if args.multi_media_id:
        exact = C.request(cfg, '/SageTVWebPlayer/api/media?id=' + str(args.multi_media_id))
        if exact.get('recording') or exact.get('segments', 0) < 2 or not all(
                item.get('canRead') for item in exact.get('files', [])):
            raise RuntimeError('Exact completed multi-segment source is unavailable')
        media_id = args.multi_media_id
        result['multiSegments'] = exact['segments']
    if args.record_current_channel:
        guide = mcp('guide.current', offset=0, limit=50)
        matches = [row for row in guide.get('channels', []) if row.get('number') == args.record_current_channel]
        if len(matches) != 1 or len(matches[0].get('currentAirings', [])) != 1:
            raise RuntimeError('Exact current test airing unavailable')
        airing = matches[0]['currentAirings'][0]
        if airing['endMs'] - int(time.time() * 1000) < 120000:
            raise RuntimeError('Current test airing has less than two minutes remaining')
        record_job = mcp('recording.test', operation='start', airing_id=airing['airingId'],
                         expected_checkpoint=airing['checkpoint'], confirm='true')
        if not record_job.get('jobId'):
            raise RuntimeError('Owned recording job ID unavailable')
        result['recordingJobId'] = record_job['jobId']
        out = ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-178'
        out.mkdir(parents=True, exist_ok=True)
        (out / 'OWNED_GROWING_JOB.json').write_text(json.dumps(record_job, indent=2), encoding='utf-8')
        deadline = time.monotonic() + 25
        while not record_job.get('recording') or not record_job.get('mediaFileId'):
            if time.monotonic() > deadline:
                raise RuntimeError('Stock recording never became active')
            time.sleep(0.5)
            record_job = mcp('recording.test', operation='status', job_id=record_job['jobId'])
        media_id = record_job['mediaFileId']
        result['growingMediaId'] = media_id
        time.sleep(20)  # actual capture before a file-relative 15-second seek
    with sync_playwright() as pw:
        for engine in (('chromium', 'webkit') if args.engine == 'both' else (args.engine,)):
            provider_disabled = False
            browser = getattr(pw, engine).launch(headless=True, **(
                {'executable_path': '/usr/local/bin/vibe-chromium', 'args': ['--no-sandbox']}
                if engine == 'chromium' and Path('/usr/local/bin/vibe-chromium').exists() else {}))
            context = browser.new_context(viewport={'width': 1280, 'height': 900},
                                          http_credentials={'username': cfg['web_username'],
                                                            'password': cfg['web_password']},
                                          service_workers='block')
            page = context.new_page()
            sessions = []
            errors = []
            hls_events = []
            hls_states = []

            def observe(response):
                global owned
                if '/api/hls' in response.url:
                    hls_events.append({'status': response.status,
                                       'method': response.request.method,
                                       'url': response.url.split('?')[0]})
                    try:
                        payload = response.json()
                        hls_states.append({key: payload.get(key) for key in
                                           ('session', 'inputMode', 'startSeconds', 'running',
                                            'playlistReady', 'segments', 'hlsSeconds', 'error')})
                        if payload.get('session') and payload['session'] not in sessions:
                            sessions.append(payload['session'])
                    except Exception:
                        pass
                match = re.search(r'/(?:hls|continuous)/([0-9a-f]{32})/stream\.(?:m3u8|ts)', response.url)
                if match and match.group(1) not in sessions:
                    sessions.append(match.group(1))
                if '/api/miniclient' in response.url and response.request.method == 'POST':
                    try:
                        payload = response.json()
                        if payload.get('session') and payload.get('clientId', '').replace(':', '').lower() == identity:
                            owned = payload['session']
                    except Exception:
                        pass

            page.on('response', observe)
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script("localStorage.setItem('sagetvWebMiniClientId','DA92A86446BE');"
                                 + ("localStorage.setItem('sagetvWebCaptionAuthority.v1',JSON.stringify({mode:'stv'}));"
                                    if args.caption_fallback else "") +
                                 "localStorage.setItem('sagetvWebStreaming.v1',JSON.stringify("
                                 "{player:'" + args.transport + "',videoMode:'" +
                                 ('auto' if args.auto_processing else 'transcode') + "',audioCodec:'" +
                                 ('auto' if args.auto_processing else 'aac') + "',"
                                 "encoder:'auto',videoKbps:4000,resolution:'" +
                                 ('480' if args.fallback else 'source') + "',"
                                 "adaptiveQuality:" + ('true' if args.adaptive_fallback else 'false') + ","
                                 "deinterlace:'auto',captions:'" + ('608' if args.caption_fallback else 'off') +
                                 "',captionAuthority:'off'}));"
                                 "localStorage.setItem('sagetvWebMiniClientSettings.v1',JSON.stringify({mute:true,adaptiveQuality:"
                                 + ('true' if args.adaptive_fallback else 'false') + "}));")
            try:
                page.goto(cfg['web_base_url'].rstrip('/') + '/SageTVWebPlayer/miniclient.html?_web178=' + engine,
                          wait_until='domcontentloaded')
                page.wait_for_function("connectionStatus.textContent.toLowerCase().startsWith('connected')", timeout=45000)
                deadline = time.monotonic() + 30
                while identity not in mcp('ui.list').get('contexts', []):
                    if time.monotonic() > deadline:
                        raise RuntimeError('Owned browser UI not registered')
                    page.wait_for_timeout(200)
                if args.provider_disabled:
                    changed = mcp('plugin.lifecycle', context=identity,
                                  plugin_id='sagetvffmpegpluginlinux',
                                  expected='true', enabled='false', confirm='true')
                    if changed.get('enabled') is not False:
                        raise RuntimeError('Optional MIM plugin did not disable')
                    provider_disabled = True
                page.wait_for_timeout(2000)
                watch_started = time.monotonic()
                watch = mcp('media.watch', context=identity, media_id=media_id,
                            from_beginning=bool(args.benchmark_label) or args.near_eof or bool(args.record_current_channel) or bool(args.multi_media_id),
                            wait_ms=15000 if args.near_eof else 0)
                result['watch'] = {key: watch.get(key) for key in
                                   ('ok', 'observed', 'fromBeginningApplied', 'seekTargetMs')}
                if not watch.get('ok'):
                    raise RuntimeError('Stock watch refused')
                try:
                    page.wait_for_function('videoPlane.videoWidth>0&&videoPlane.currentTime>1&&!videoPlane.paused',
                                           timeout=40000 if args.record_current_channel else 25000)
                except Exception:
                    result['failureDetail'] = {'engine': engine, 'sessions': sessions,
                                               'errors': errors[:3], 'hlsEvents': hls_events[-20:],
                                               'hlsStates': hls_states[-20:],
                                               'ui': mcp('ui.state', context=identity),
                                               'browser': page.evaluate("()=>({connection:connectionStatus.textContent,"
                                                                        "videoWidth:videoPlane.videoWidth,"
                                                                        "currentTime:videoPlane.currentTime,"
                                                                        "paused:videoPlane.paused,error:videoPlane.error?.code??null})")}
                    if sessions:
                        try:
                            result['failureDetail']['hls'] = C.request(
                                cfg, '/SageTVWebPlayer/api/hls?session=' + sessions[-1])
                        except Exception as error:
                            result['failureDetail']['hlsError'] = str(error)
                    if owned:
                        try:
                            result['failureDetail']['miniClient'] = C.request(
                                cfg, '/SageTVWebPlayer/api/miniclient?action=status&session=' + owned)
                        except Exception as error:
                            result['failureDetail']['miniClientError'] = str(error)
                    raise
                first_picture_seconds = time.monotonic() - watch_started
                deadline = time.monotonic() + 15
                while not sessions and time.monotonic() < deadline:
                    page.wait_for_timeout(200)
                if not sessions:
                    raise RuntimeError('No HLS session observed')
                hls = C.request(cfg, '/SageTVWebPlayer/api/hls?session=' + sessions[-1])
                if hls.get('inputMode') != result['expectedInputMode']:
                    raise RuntimeError('Unexpected Web producer: ' + str(hls.get('inputMode')))
                if not (args.fallback or args.caption_fallback or args.adaptive_fallback or args.provider_disabled or args.record_current_channel or args.multi_media_id):
                    proof_deadline = time.monotonic() + 8
                    while time.monotonic() < proof_deadline and hls.get('encoder') in ('', 'provider-pending'):
                        page.wait_for_timeout(250)
                        hls = C.request(cfg, '/SageTVWebPlayer/api/hls?session=' + sessions[-1])
                    if hls.get('encoder') in ('', 'provider-pending'):
                        raise RuntimeError('Shared provider execution proof never reached Web diagnostics')
                selected = (hls.get('streamSettings', {}).get('effective') or {}).get('audioStreamIndex')
                if args.audio_track >= 0:
                    page.wait_for_function(
                        "Array.from(document.querySelector('#stream_audioTrack').options)"
                        ".some(option=>option.value==='" + str(args.audio_track) + "')", timeout=15000)
                    # The settings pane is collapsed during playback; exercise
                    # its real change handler without requiring visible layout.
                    page.evaluate("value=>{const select=document.querySelector('#stream_audioTrack');"
                                  "select.value=String(value);select.dispatchEvent(new Event('change',{bubbles:true}));}",
                                  args.audio_track)
                    deadline = time.monotonic() + 30
                    while time.monotonic() < deadline:
                        page.wait_for_timeout(300)
                        if not sessions:
                            continue
                        try:
                            hls = C.request(cfg, '/SageTVWebPlayer/api/hls?session=' + sessions[-1])
                        except Exception:
                            continue
                        selected = (hls.get('streamSettings', {}).get('effective') or {}).get('audioStreamIndex')
                        if selected == args.audio_track and hls.get('inputMode') == result['expectedInputMode']:
                            break
                    if selected != args.audio_track:
                        raise RuntimeError('Per-session audio selection did not apply: ' +
                                           str(page.locator('#streamingResult').inner_text()))
                start = page.evaluate('videoPlane.currentTime')
                try:
                    page.wait_for_function('start=>videoPlane.currentTime>start+1&&!videoPlane.paused',
                                           arg=start, timeout=12000)
                except Exception:
                    result['failureDetail'] = {
                        'engine': engine, 'stage': 'post-selection playback',
                        'startingVideoTime': start, 'selectedAudio': selected,
                        'streamingResult': page.locator('#streamingResult').inner_text(),
                        'browser': page.evaluate("()=>({time:videoPlane.currentTime,paused:videoPlane.paused,"
                                                 "width:videoPlane.videoWidth,readyState:videoPlane.readyState,"
                                                 "error:videoPlane.error?.code??null})"),
                        'hls': hls, 'ui': mcp('ui.state', context=identity)}
                    raise
                after = page.evaluate('videoPlane.currentTime')
                if after <= start + 1:
                    raise RuntimeError('Decoded video did not advance')
                seek_target = 890000 if args.near_eof else args.benchmark_seek_ms
                seek_started = time.monotonic()
                seek = mcp('media.seek', context=identity, target_ms=seek_target, absolute=False)
                if not seek.get('ok'):
                    raise RuntimeError('Stock seek refused')
                seek_deadline = time.monotonic() + 35
                presented = None
                while time.monotonic() < seek_deadline:
                    page.wait_for_timeout(250)
                    if not owned:
                        continue
                    state = C.request(cfg, '/SageTVWebPlayer/api/miniclient?action=playbackState&session=' + owned)
                    presented = state.get('displayedPositionMs')
                    if presented is not None and seek_target-1000 <= presented <= seek_target+7000 and state.get('phase') == 'playing':
                        break
                if presented is None or not seek_target-1000 <= presented <= seek_target+7000:
                    raise RuntimeError('Seek did not present the requested position: ' + str(presented))
                seek_presented_seconds = time.monotonic() - seek_started
                page.wait_for_function('videoPlane.videoWidth>0&&!videoPlane.paused', timeout=15000)
                if args.near_eof:
                    eof_deadline=time.monotonic()+30
                    current={}
                    observer_errors=[]
                    while time.monotonic()<eof_deadline:
                        page.wait_for_timeout(300)
                        try:
                            current=C.request(cfg, '/SageTVWebPlayer/api/hls?session=' + sessions[-1],
                                              timeout=3)
                        except Exception as observer_error:
                            observer_errors.append(type(observer_error).__name__)
                            continue
                        if current.get('endList') and current.get('exitCode') == 0:
                            break
                    else:
                        raise RuntimeError('Continuous TS near EOF did not complete cleanly: '+
                                           str({'endList':current.get('endList'),'exitCode':current.get('exitCode'),
                                                'error':current.get('error'),
                                                'observerErrors':observer_errors[-4:]}))
                    result['eof']={'endList':current.get('endList'),'exitCode':current.get('exitCode'),
                                   'observerErrors':observer_errors[-4:]}
                if errors:
                    raise RuntimeError('Browser page errors: ' + str(errors[:2]))
                result['engines'].append({'engine': engine, 'inputMode': hls.get('inputMode'),
                                          'audioStreamIndex': selected,
                                          'encoder': hls.get('encoder'), 'hardware': hls.get('hardware'),
                                          **({'watchToFirstPictureSeconds': round(first_picture_seconds, 3),
                                              'seekToPresentedSeconds': round(seek_presented_seconds, 3)}
                                             if args.benchmark_label else {}),
                                          'decodedFrames': page.evaluate('videoPlane.getVideoPlaybackQuality?.().totalVideoFrames??null'),
                                          'seekPresentedMs': presented, 'sessionCount': len(sessions)})
            finally:
                try:
                    retire()
                    if provider_disabled:
                        restored = mcp('plugin.lifecycle', context=identity,
                                       plugin_id='sagetvffmpegpluginlinux',
                                       expected='false', enabled='true', confirm='true')
                        if restored.get('enabled') is not True:
                            raise RuntimeError('Optional MIM plugin was not restored')
                        provider_disabled = False
                finally:
                    context.close()
                    browser.close()
    result['passed'] = True
finally:
    original_error = sys.exc_info()[1]
    if original_error is not None:
        result['failure'] = repr(original_error)
    if owned:
        retire()
    if record_job and record_job.get('jobId'):
        # SageTV may retain its UI context briefly after the browser socket
        # closes. The stock recording guard refuses Stop until it has retired.
        deadline = time.monotonic() + 90
        while time.monotonic() < deadline:
            activity = C.activity(cfg)
            if activity.get('uiContextCount') == 0 and activity.get('connectedClientCount') == 0:
                break
            time.sleep(0.5)
        try:
            stopped = mcp('recording.test', operation='stop', job_id=record_job['jobId'], confirm='true')
            result['recordingStopSubmitted'] = stopped.get('stopSubmitted') is True
            deadline = time.monotonic() + 15
            while stopped.get('recording') and time.monotonic() < deadline:
                time.sleep(0.5)
                stopped = mcp('recording.test', operation='status', job_id=record_job['jobId'])
            result['recordingStopped'] = stopped.get('recording') is False
        except Exception as stop_error:
            result['recordingStopError'] = repr(stop_error)
    # Stock UI contexts can outlive the already-closed browser socket briefly;
    # wait for their independent retirement before recording the final guard.
    deadline = time.monotonic() + 45
    while time.monotonic() < deadline:
        try:
            result['finalActivity'] = C.activity(cfg)
        except Exception as error:
            result['finalActivityError'] = str(error)
            time.sleep(0.5)
            continue
        if result['finalActivity'].get('safeToRestart'):
            break
        time.sleep(0.5)
    out = ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-178'
    out.mkdir(parents=True, exist_ok=True)
    name = ('BENCH_' + args.benchmark_label + '.json' if args.benchmark_label else
            'STOCK232_BROWSER_TS_EOF.json' if args.near_eof else
            'STOCK232_BROWSER_GROWING_FALLBACK_'+args.engine.upper()+'.json' if args.record_current_channel else
            'STOCK232_BROWSER_MULTI_FALLBACK.json' if args.multi_media_id else
            'STOCK232_BROWSER_CAPTION_FALLBACK.json' if args.caption_fallback else
            'STOCK232_BROWSER_ADAPTIVE_FALLBACK.json' if args.adaptive_fallback else
            'STOCK232_BROWSER_NO_PROVIDER_'+args.engine.upper()+'_'+args.transport.upper()+'.json' if args.provider_disabled else
            ('STOCK232_BROWSER_TS_FALLBACK.json' if args.transport == 'mpegts' else 'STOCK232_BROWSER_FALLBACK.json') if args.fallback else
            'STOCK232_BROWSER_TS_AUTO.json' if args.transport == 'mpegts' and args.auto_processing else
            'STOCK232_BROWSER_TS_AUDIO2.json' if args.transport == 'mpegts' and args.audio_track == 2 else
            'STOCK232_BROWSER_WS.json' if args.transport == 'websocket' else
            'STOCK232_BROWSER_TS.json' if args.transport == 'mpegts' else
            'STOCK232_BROWSER_AUTO.json' if args.auto_processing else
            'STOCK232_BROWSER_AUDIO2.json' if args.audio_track == 2 else 'STOCK232_BROWSER.json')
    (out / name).write_text(
        json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps({'passed': result['passed'], 'engines': result['engines'],
                      'finalActivity': result['finalActivity'].get('safeToRestart')}))
    if result.get('recordingStopError') and original_error is None:
        raise RuntimeError('Owned test recording could not be stopped: ' + result['recordingStopError'])
