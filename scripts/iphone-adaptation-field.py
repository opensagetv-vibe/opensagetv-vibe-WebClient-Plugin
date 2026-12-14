"""WEB-127 physical iPhone native/MSE HLS buffer-policy qualification.

Normal settings/controller and actual native buffer reports only. Explicit
8x local playback is a bounded accelerated-drain stimulus, NOT shaped WAN.
No policy clock/target/report injection; BLE Enter only for real activation.
"""
import argparse, asyncio, importlib.util, json, logging, re, shlex, sys, time
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
BRIDGE = ROOT.parent / 'ESP32-IOS-Bridge'
sys.path.insert(0, str(BRIDGE / 'tools/native_inspector'))
import wireless_inspect as W
from field_hid import InputOwner
spec = importlib.util.spec_from_file_location('commission', ROOT / 'scripts/commission-mobile.py')
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
cfg = C.configuration()
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--deadline-utc', required=True)
p.add_argument('--player', choices=('native', 'hls'), default='native')
p.add_argument('--maximum-kbps', type=int, choices=(4000,8000), default=4000)
p.add_argument('--drain', action='store_true')
p.add_argument('--ceiling', action='store_true', help='Observe real cooldown-separated recovery all the way to the selected ceiling')
p.add_argument('--network-pressure', action='store_true', help='Use page-local WebKit Network.setEmulatedConditions, if supported; always reset on exit')
p.add_argument('--latency-pressure', action='store_true', help='Delay only this inspected page\'s generated HLS segment requests by four seconds; not bandwidth emulation')
p.add_argument('--eof', action='store_true', help='After adaptive seek checks, observe the canonical 90-second fixture through natural native EOF')
p.add_argument('--pressure-control', action='store_true', help='Disable adjustment, apply 90s of page-local segment latency, remove it and verify same-producer frame recovery')
a = p.parse_args()
if a.ceiling and (a.drain or a.network_pressure or a.latency_pressure or a.pressure_control):
    p.error('Healthy ceiling qualification is separate from pressure controls')
deadline = datetime.fromisoformat(a.deadline_utc.replace('Z', '+00:00'))
assert deadline.tzinfo and 120 < (deadline - datetime.now(timezone.utc)).total_seconds() <= 14400
identity, fixture = '123c8282e1ee', 20893
out = (ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-127')
out.mkdir(parents=True, exist_ok=True)
stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
path = out / (stamp + '-iphone-native-adaptation.json')
report = dict(passed=False, physicalPhone=True, actualNativeSafari=a.player=='native', actualHlsMse=a.player=='hls',
              actualRoute='Native HLS' if a.player=='native' else 'HLS/MSE',
              minimumKbps=1000, maximumKbps=a.maximum_kbps,
              measuredPhysicalWan=False, stimulus='page-local segment request latency' if a.latency_pressure else 'page-local 1000kbps emulation' if a.network_pressure else '8x accelerated media consumption' if a.drain else 'healthy LAN',
              rows=[], cleanup=[], inputReplayed=False, policyUnmodified=True, syntheticBufferReports=False)


def save():
    path.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')


def mcp(action, **values):
    return C.request(cfg, '/v1/control', dict(action=action, **values), mcp=True, timeout=12)


def guard(expected=fixture):
    state = C.activity(cfg)
    if state['recordingCount'] or state['connectedClientCount'] or mcp('ui.list')['contexts'] != [identity]:
        raise RuntimeError('Preserve unrelated activity')
    state = mcp('ui.state', context=identity)
    if state.get('fullyLoaded') and state.get('media', {}).get('mediaFileId') != expected:
        raise RuntimeError('Preserve unrelated source')
    return state


original = W.evaluate


class Trigger:
    def read_text(self, **_):
        return '__IPHONE_NATIVE_ADAPTATION__'


async def evaluate(session, expression):
    if expression != '__IPHONE_NATIVE_ADAPTATION__':
        return await original(session, expression)
    owner = InputOwner('192.168.10.113', (BRIDGE / 'build/native-inspector/token.txt').read_text().strip())
    closing = installed = borrowed = watched = network_changed = False
    current_fixture = fixture
    latency_installed = False
    latency_tasks = set()
    latency_release = asyncio.Event()
    network_dispatch = session._missing_id_in_message
    latency_pattern = r'^http://192\.168\.10\.232:8080/SageTVWebPlayer/hls/[a-f0-9]{32}/seg_[0-9]{5,}\.ts$'

    async def protocol(command, **values):
        raw = await asyncio.wait_for(session.send_command(command, **values), 8)
        if 'params' in raw and 'message' in raw['params']:
            raw = json.loads(raw['params']['message'])
        if raw.get('error'):
            raise RuntimeError('Phone protocol unavailable: ' + str(raw['error'].get('message',command))[:140])
        return raw

    async def release_request(request_id, delayed):
        try:
            if delayed:
                try:
                    await asyncio.wait_for(latency_release.wait(), 4)
                except asyncio.TimeoutError:
                    pass
            await protocol('Network.interceptContinue', requestId=request_id, stage='request')
            report['segmentLatency']['continued'] += 1
        except Exception as error:
            report['segmentLatency']['continueErrors'] += 1
            report['segmentLatency']['lastContinueError'] = str(error)[:200] if isinstance(error, RuntimeError) else type(error).__name__

    def intercepted(message):
        values = message.get('params', {})
        delayed = bool(re.fullmatch(latency_pattern, values.get('request', {}).get('url', '')))
        report['segmentLatency']['intercepted'] += int(delayed)
        task = asyncio.create_task(release_request(values['requestId'], delayed))
        latency_tasks.add(task)
        task.add_done_callback(latency_tasks.discard)

    async def latency_begin():
        nonlocal latency_installed
        if 'Network.requestIntercepted' in session.response_methods:
            raise RuntimeError('Preserve existing network interception owner')
        report['segmentLatency'] = dict(intercepted=0, continued=0, continueErrors=0, delayMs=4000)
        latency_installed = True
        # Enable the Network agent, but never log resource headers, cookies,
        # auth or payload events. Only the exact segment interception is used.
        def bounded_dispatch(message):
            name = message.get('method', '')
            if name.startswith('Network.') and name != 'Network.requestIntercepted':
                return
            network_dispatch(message)
        session._missing_id_in_message = bounded_dispatch
        session.response_methods['Network.requestIntercepted'] = intercepted
        await protocol('Network.enable')
        await protocol('Network.addInterception', url=latency_pattern, stage='request', isRegex=True)
        await protocol('Network.setInterceptionEnabled', enabled=True)

    async def latency_end():
        nonlocal latency_installed
        latency_release.set()
        if latency_tasks:
            await asyncio.wait_for(asyncio.gather(*tuple(latency_tasks)), 10)
        await protocol('Network.setInterceptionEnabled', enabled=False)
        await protocol('Network.removeInterception', url=latency_pattern, stage='request', isRegex=True)
        await protocol('Network.disable')
        if session.response_methods.get('Network.requestIntercepted') is not intercepted:
            raise RuntimeError('Network interception owner changed')
        del session.response_methods['Network.requestIntercepted']
        session._missing_id_in_message = network_dispatch
        latency_installed = False
        report['segmentLatency']['restored'] = True

    async def network_limit(kbps):
        nonlocal network_changed
        # WebKit protocol units are bytes/second. This is page-local network
        # emulation, never an OS/Wi-Fi/VPN change or measured physical WAN.
        network_changed = True  # reset even if the response is uncertain
        raw = await asyncio.wait_for(session.send_command('Network.setEmulatedConditions', bandwidth=kbps*125, latency=0), 8)
        if 'params' in raw and 'message' in raw['params']:
            raw = json.loads(raw['params']['message'])
        if raw.get('error'):
            if raw['error'].get('code') == -32601:
                network_changed = False  # known absent command did not change the page
            raise RuntimeError('Page-local network emulation unavailable: ' + str(raw['error'].get('message','protocol refused'))[:100])
        report['pageNetworkLimitKbps'] = kbps
        save()

    async def ev(code):
        if not closing and (deadline - datetime.now(timezone.utc)).total_seconds() < 90:
            raise RuntimeError('User deadline: restore now')
        return await original(session, code)

    async def sample():
        return await ev("(()=>{const v=videoPlane,s=__nativeAdapt,p=s.player;let ahead=0;for(let i=0;i<v.buffered.length;i++)if(v.currentTime>=v.buffered.start(i)&&v.currentTime<=v.buffered.end(i))ahead=v.buffered.end(i)-v.currentTime;return{time:v.currentTime,frames:s.frames,paused:v.paused,ready:v.readyState,rate:v.playbackRate,ahead,error:v.error?.code||null,blocked:!autoplayBtn.hidden,native:!!v.currentSrc&&!v.currentSrc.startsWith('blob:'),producer:p?.snapshot().id||'',engine:p?.snapshot().browserEngine,repairAttempted:!!p?.nativeBufferRepairAttempted,frameAgeMs:p?.presentedFrame?Date.now()-p.presentedFrame.at:null,clockAgeMs:p?Date.now()-p.lastPlayProgress:null,reports:s.reports.slice(-12),changes:s.changes.slice(-12),session:s.session,timeline:timelinePhase.textContent,stats:stats.textContent.slice(0,2600)}})()")

    async def wait(predicate, label, seconds=120):
        end, last = time.monotonic() + seconds, None
        while time.monotonic() < end:
            last = await sample()
            report['phase'] = label
            report['last'] = last
            save()
            if last['error']:
                raise RuntimeError('Native decoder error during ' + label)
            if predicate(last):
                return last
            await asyncio.sleep(.5)
        raise RuntimeError('Timed out ' + label + '; no replay')

    async def change_accepted(value):
        r = await asyncio.to_thread(mcp, 'media.control', context=identity, operation=value)
        if not r.get('accepted'):
            raise RuntimeError('Control rejected: ' + value)

    async def output_status(value, packets=False):
        producer = value['producer']
        status = await asyncio.to_thread(C.request, cfg, '/SageTVWebPlayer/api/hls?session=' + producer)
        effective = status.get('streamSettings', {}).get('effective', {})
        result = dict(targetKbps=effective.get('videoTargetKbps'), encoder=status.get('encoder'),
                      fullGpu=all(status.get(k) for k in ('hardware','hardwareDecode','hardwareFilters')))
        if not packets:
            return result
        first = int(status.get('segments', 0))
        end = time.monotonic() + 15
        while time.monotonic() < end:
            status = await asyncio.to_thread(C.request, cfg, '/SageTVWebPlayer/api/hls?session=' + producer)
            if int(status.get('segments', 0)) >= first + 4:
                break
            await asyncio.sleep(.4)
        else:
            raise RuntimeError('No fresh completed encoded measurement window')
        def measure():
            number = int(status['segments']) - 1
            measured = []
            with C.ssh(cfg) as ssh:
                for index in range(number - 2, number + 1):
                    source = '/tmp/sagetv-webplayer-hls/' + producer + '/seg_' + str(index).zfill(5) + '.ts'
                    command = ['docker','exec',cfg['unraid_container_name'],
                               '/opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffprobe',
                               '-v','error','-select_streams','v:0','-show_packets',
                               '-show_entries','packet=pts_time,duration_time,size','-of','json',source]
                    data = json.loads(C.remote(ssh, ' '.join(shlex.quote(x) for x in command)))
                    measured.extend(data['packets'])
            begin = min(float(x['pts_time']) for x in measured)
            finish = max(float(x['pts_time']) + float(x.get('duration_time', '0')) for x in measured)
            return dict(measuredVideoKbps=round(sum(int(x['size']) for x in measured)*8/(finish-begin)/1000, 3),
                        completedSegments=3, packetCount=len(measured), measuredSeconds=round(finish-begin,3))
        result.update(await asyncio.to_thread(measure))
        return result

    try:
        if (await asyncio.to_thread(guard)).get('fullyLoaded'):
            raise RuntimeError('Require stopped exact phone')
        info = await asyncio.to_thread(mcp, 'media.resolve_exact_path', path='/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts')
        if info.get('mediaFileId') != fixture:
            raise RuntimeError('Long generated fixture changed')
        checkpoint = await ev("(()=>{if(document.visibilityState!=='visible'||window.__nativeAdapt||videoPlane.readyState)throw Error('Require visible stopped phone');const s=window.__nativeAdapt={done:false,frames:0,reports:[],changes:[],session:null,keys:['sagetvWebStreaming.v1','sagetvWebMiniClientSettings.v1','sagetvWebCaptionAuthority.v1']};s.saved=s.keys.map(k=>localStorage.getItem(k));s.original=SageMiniStreaming.normalize(JSON.parse(s.saved[0]||'{}'));s.client=SageMiniCore.normalizeSettings(JSON.parse(s.saved[1]||'{}'));const cb=()=>{if(!s.done){s.frames++;videoPlane.requestVideoFrameCallback(cb)}};videoPlane.requestVideoFrameCallback(cb);return{keys:s.keys,saved:s.saved}})()")
        installed = True
        await ev("(()=>{const s=__nativeAdapt;s.originalStart=SageMiniPlayback.prototype.start;s.startObserver=function(...a){s.player=this;return s.originalStart.apply(this,a)};SageMiniPlayback.prototype.start=s.startObserver;return true})()")
        (out / (stamp + '-native-profiles.private.json')).write_text(json.dumps(checkpoint), encoding='utf-8')
        await ev("(()=>{const s=__nativeAdapt;s.realFetch=window.fetch;s.fetch=function(input,o){const u=new URL(typeof input==='string'?input:input instanceof URL?input.href:input.url,location.href),act=u.searchParams.get('action')||new URLSearchParams(o?.body||'').get('action');if(u.pathname.endsWith('/api/miniclient')){const id=u.searchParams.get('session')||new URLSearchParams(o?.body||'').get('session');if(id)s.session=id}const r=s.realFetch.apply(this,arguments);if(act==='bufferReport')r.then(x=>x.clone().json()).then(j=>{if(!s.done){s.reports.push({at:performance.now(),reason:j.reason,targetKbps:j.targetKbps,minimumKbps:j.minimumKbps,maximumKbps:j.maximumKbps,reserveMs:j.reserveMs,samples:j.samples});if(s.reports.length>200)s.reports.shift()}}).catch(()=>{});if(act==='qualityPrepare')r.then(x=>x.clone().json()).then(j=>{if(!s.done)s.changes.push({at:performance.now(),session:j.session,ok:j.ok,stale:j.stale})}).catch(()=>{});return r};window.fetch=s.fetch;return true})()")
        borrowed = True
        await ev("(()=>{const s=__nativeAdapt,v=SageMiniStreaming.normalize({...s.original,player:"+json.dumps(a.player)+",videoMode:'transcode',encoder:'auto',videoKbps:"+str(a.maximum_kbps)+",resolution:'720',runtimeBitrateControl:false});for(const k of Object.keys(SageMiniStreaming.DEFAULTS)){const e=document.getElementById('stream_'+k);if(e){if(e.type==='checkbox')e.checked=!!v[k];else e.value=String(v[k])}}saveStreaming.click();return true})()")
        await wait(lambda s: s['session'] is not None, 'owned session observed', 15)
        await ev("(()=>{if(saveStreaming.disabled)throw Error('Profile busy');maxBufferSeconds.value='30';maxBufferSeconds.dispatchEvent(new Event('change',{bubbles:true}));adaptiveMinimumKbps.value='1000';adaptiveMinimumKbps.dispatchEvent(new Event('change',{bubbles:true}));return true})()")
        await asyncio.sleep(1)
        await ev("(()=>{if(saveStreaming.disabled)throw Error('Profile busy');automaticBitrateAdjustment.value="+json.dumps('off' if a.pressure_control else 'switching')+";automaticBitrateAdjustment.dispatchEvent(new Event('change',{bubbles:true}));return true})()")
        await asyncio.sleep(1)
        actual = await ev("(()=>({client:SageMiniCore.normalizeSettings(JSON.parse(localStorage.getItem('sagetvWebMiniClientSettings.v1')||'{}')),stream:SageMiniStreaming.normalize(JSON.parse(localStorage.getItem('sagetvWebStreaming.v1')||'{}')),busy:saveStreaming.disabled}))()")
        if actual['busy'] or actual['client']['adaptiveQuality'] == a.pressure_control or actual['stream']['player'] != a.player or actual['stream']['videoKbps'] != a.maximum_kbps:
            raise RuntimeError('Normal saved adaptive profile not confirmed')
        report['borrowedProfileConfirmed'] = True
        if not (await asyncio.to_thread(mcp, 'media.clear_watched', media_id=fixture, confirm='true')).get('ok'):
            raise RuntimeError('Generated reset rejected')
        watched = True
        began = time.monotonic()
        if not (await asyncio.to_thread(mcp, 'media.watch', context=identity, media_id=fixture, wait_ms=0)).get('accepted'):
            raise RuntimeError('Watch rejected')
        activated = False
        while time.monotonic() - began < 60:
            first = await sample()
            if first['blocked'] and not activated:
                activated = True
                await ev('autoplayBtn.focus();true')
                await owner.arm()
                await owner.send('key', key='enter')
                await owner.close()
            if first['native'] == (a.player=='native') and first['frames'] >= 5 and not first['paused'] and first['time'] > .1:
                break
            await asyncio.sleep(.1)
        else:
            raise RuntimeError('No actual native startup')
        report['rows'].append(dict(gate='native-startup', firstPictureWitnessMs=round((time.monotonic() - began)*1000), sample=first))
        if a.pressure_control:
            await wait(lambda s: s['time'] > first['time']+10 and s['frames'] > first['frames']+30, 'normal-speed fixed control before pressure', 25)
            await latency_begin()
            end = time.monotonic() + 90
            report['controlledPressureSamples'] = []
            while time.monotonic() < end:
                pressure = await sample()
                report['controlledPressureSamples'].append(pressure)
                save()
                await asyncio.sleep(2)
            before_release = await sample()
            await latency_end()
            report['pressureRemovedAt'] = dict(monotonic=time.monotonic(), sample=before_release)
            recovered = await wait(lambda s: s['producer']==before_release['producer'] and s['frames'] > before_release['frames']+15 and s['time'] > before_release['time']+.5 and not s['paused'] and s['ready']>=2, 'same-producer normal-speed recovery after removing latency', 60)
            report['rows'].append(dict(gate='fixed-control-same-producer-recovery-after-latency-removal', before=before_release, after=recovered, output=await output_status(recovered, packets=True)))
            report['passed'] = True
            return dict(passed=True, rows=len(report['rows']))
        up = await wait(lambda s: len(s['changes']) >= 1 and s['producer'] == s['changes'][-1].get('session') and not s['paused'] and s['ready'] >= 2, 'automatic native upward handoff', 125)
        base = up['time']
        up = await wait(lambda s: s['time'] > base + 1 and not s['paused'], 'sustained native rate handoff', 20)
        up_output = await output_status(up, packets=True)
        if a.ceiling and a.player=='native' and (not up['native'] or up['repairAttempted']):
            raise RuntimeError('Healthy native ceiling unexpectedly changed decoder')
        report['rows'].append(dict(gate='automatic-native-upshift', sample=up, output=up_output))
        print('PASS actual iPhone '+report['actualRoute']+' automatic upward handoff and sustained frames', flush=True)
        if a.network_pressure or a.latency_pressure:
            old_producer, count = up['producer'], len(up['changes'])
            if a.latency_pressure:
                await latency_begin()
                end = time.monotonic() + 20
                while report['segmentLatency']['intercepted'] < 2:
                    if time.monotonic() > end:
                        raise RuntimeError('Native media requests not observable to inspector; latency stimulus unqualified')
                    await asyncio.sleep(.3)
            else:
                await network_limit(1000)
            reduced = await wait(lambda s: len(s['changes']) > count and any(0 < (r.get('targetKbps') or 0) < up_output['targetKbps'] for r in s['reports']) and s['producer'] != old_producer and s['producer'] == s['changes'][-1].get('session') and not s['paused'] and s['ready'] >= 2, 'native emulated-pressure replacement', 180)
            measured = await output_status(reduced, packets=True)
            if not 1000 <= measured['targetKbps'] < up_output['targetKbps']:
                raise RuntimeError('No genuine native downward encoder change under emulated pressure')
            report['rows'].append(dict(gate='automatic-native-page-network-downshift', sample=reduced, output=measured))
            if a.latency_pressure:
                await latency_end()
            else:
                await network_limit(0)
            print('PASS iPhone '+report['actualRoute']+' automatic page-local pressure downshift; limit removed', flush=True)
        if a.drain:
            initial_changes = len(up['changes'])
            await ev('videoPlane.playbackRate=8;true')
            reduced = await wait(lambda s: len(s['changes']) > initial_changes and any(0 < (r.get('targetKbps') or 0) < up_output['targetKbps'] for r in s['reports']) and s['producer'] == s['changes'][-1].get('session'), 'accelerated real-buffer drain downshift', 85)
            await ev('videoPlane.playbackRate=1;true')
            report['rows'].append(dict(gate='automatic-native-accelerated-drain', sample=reduced, output=await output_status(reduced)))
            print('PASS native automatic real-buffer drain response (8x stimulus, not WAN)', flush=True)
        # Observe another real provider decision and decoded successor; never
        # replace a missed policy event with a manual bitrate request.
        before = await sample()
        recovered = await wait(lambda s: len(s['changes']) > len(before['changes']) and s['producer'] == s['changes'][-1].get('session') and not s['paused'] and s['ready'] >= 2, 'automatic native recovery handoff', 130)
        report['rows'].append(dict(gate='automatic-native-recovery', sample=recovered, output=await output_status(recovered, packets=True)))
        if a.ceiling and a.player=='native' and (not recovered['native'] or recovered['repairAttempted']):
            raise RuntimeError('Healthy native recovery unexpectedly changed decoder')
        if a.ceiling:
            current = recovered
            target = report['rows'][-1]['output']['targetKbps']
            while target < a.maximum_kbps:
                count = len(current['changes'])
                previous_target = target
                current = await wait(lambda s: len(s['changes']) > count and s['producer'] == s['changes'][-1].get('session') and not s['paused'] and s['ready'] >= 2, 'automatic native next ceiling step', 130)
                base = current['time']
                current = await wait(lambda s: s['time'] > base + 1 and not s['paused'], 'sustained ceiling step pictures', 15)
                if a.player=='native' and (not current['native'] or current['repairAttempted']):
                    raise RuntimeError('Healthy native ceiling step unexpectedly changed decoder')
                measured = await output_status(current, packets=True)
                target = measured['targetKbps']
                if not previous_target < target <= a.maximum_kbps:
                    raise RuntimeError('Native recovery did not remain within saved ceiling')
                report['rows'].append(dict(gate='automatic-native-ceiling-step', sample=current, output=measured))
                save()
                print('PASS actual native automatic ceiling step ' + str(target) + 'kbps', flush=True)
            report['nativeCeilingConfirmedKbps'] = target
        await change_accepted('pause')
        paused = await wait(lambda s: s['paused'], 'native Pause', 10)
        await asyncio.sleep(1)
        held = await sample()
        if abs(held['time'] - paused['time']) > .3:
            raise RuntimeError('Paused native clock moved')
        await change_accepted('play')
        await wait(lambda s: not s['paused'] and s['frames'] > held['frames'] + 5, 'native Play', 15)
        if not (await asyncio.to_thread(mcp, 'media.seek', context=identity, target_ms=42000)).get('accepted'):
            raise RuntimeError('Post-adaptation seek rejected')
        sought = await wait(lambda s: 'Displayed 0:42' in s['stats'] or 'Displayed 0:43' in s['stats'] or 'Displayed 0:42' in s.get('timeline',''), 'post-adaptation target picture', 35)
        report['rows'].append(dict(gate='native-post-adaptation-Pause-seek-Play', sample=sought))
        if a.eof:
            await asyncio.to_thread(guard)
            await change_accepted('stop')
            watched = False
            await wait(lambda s: s['paused'] and s['ready'] == 0, 'long fixture release before EOF', 20)
            eof_info = await asyncio.to_thread(mcp, 'media.resolve_exact_path', path='/var/media/OpenSageTV_Vibe_Tests/VibeCaptionTest-1080i-CEA608-90s-2s.ts')
            if eof_info.get('mediaFileId') != 20905:
                raise RuntimeError('Canonical EOF fixture changed')
            await ev("(()=>{const s=__nativeAdapt;s.ended=0;s.endListener=()=>s.ended++;videoPlane.addEventListener('ended',s.endListener);return true})()")
            current_fixture = 20905
            if not (await asyncio.to_thread(mcp, 'media.clear_watched', media_id=current_fixture, confirm='true')).get('ok'):
                raise RuntimeError('Canonical EOF reset rejected')
            watched = True
            if not (await asyncio.to_thread(mcp, 'media.watch', context=identity, media_id=current_fixture, wait_ms=0)).get('accepted'):
                raise RuntimeError('Canonical EOF Watch rejected')
            eof_started = await wait(lambda s: s['native'] == (a.player=='native') and not s['paused'] and s['time'] > .2 and s['ready'] >= 2, 'EOF fixture pictures', 45)
            end = time.monotonic() + 125
            while time.monotonic() < end:
                tail = await ev("(()=>({ended:__nativeAdapt.ended,time:videoPlane.currentTime,error:videoPlane.error?.code||null,message:osdMessage.textContent,captionLength:localCaptions.textContent.trim().length}))()")
                if tail['error']:
                    raise RuntimeError('Actual native EOF decoder error')
                if tail['ended']:
                    await asyncio.sleep(1)
                    terminal = await ev("({ended:__nativeAdapt.ended,message:osdMessage.textContent,captionLength:localCaptions.textContent.trim().length})")
                    if 'Buffering' in terminal['message']:
                        raise RuntimeError('Native EOF left a buffering spinner')
                    report['rows'].append(dict(gate='natural-native-recording-EOF-no-refill-deadlock', sample=tail, terminal=terminal))
                    print('PASS actual native natural recording EOF without refill deadlock', flush=True)
                    break
                await asyncio.sleep(.3)
            else:
                report['eofLast'] = tail
                raise RuntimeError('No natural native ended event within canonical duration')
        report['passed'] = True
    except Exception:
        # Preserve the failure before teardown overwrites report.last.
        report['failurePhase'] = report.get('phase')
        report['failureSample'] = report.get('last')
        raise
    finally:
        closing = True
        if latency_installed:
            try:
                await latency_end()
            except Exception:
                report['cleanup'].append('Page segment interception reset uncertain')
        if network_changed:
            try:
                await network_limit(0)
                report['pageNetworkRestored'] = True
            except Exception:
                report['cleanup'].append('Page network emulation reset uncertain')
        if installed:
            try:
                await ev('videoPlane.playbackRate=1;true')
                if watched and (await asyncio.to_thread(guard, current_fixture)).get('fullyLoaded'):
                    watched = False
                    await change_accepted('stop')
                await wait(lambda s: s['paused'] and s['ready'] == 0, 'native decoder teardown', 20)
            except Exception:
                report['cleanup'].append('Owned stop/decoder teardown uncertain')
            if borrowed:
                try:
                    await ev("(()=>{const s=__nativeAdapt,v=s.original;for(const k of Object.keys(SageMiniStreaming.DEFAULTS)){const e=document.getElementById('stream_'+k);if(e){if(e.type==='checkbox')e.checked=!!v[k];else e.value=String(v[k])}}maxBufferSeconds.value=String(s.client.maxBufferSeconds);maxBufferSeconds.dispatchEvent(new Event('change',{bubbles:true}));adaptiveMinimumKbps.value=String(s.client.adaptiveMinimumKbps);adaptiveMinimumKbps.dispatchEvent(new Event('change',{bubbles:true}));return true})()")
                    await asyncio.sleep(1)
                    await ev("(()=>{const s=__nativeAdapt;automaticBitrateAdjustment.value=!s.client.adaptiveQuality?'off':s.original.runtimeBitrateControl?'inplace':'switching';automaticBitrateAdjustment.dispatchEvent(new Event('change',{bubbles:true}));return true})()")
                    await asyncio.sleep(1)
                    report['profilesRestored'] = await ev("(()=>{const s=__nativeAdapt;for(let i=0;i<s.keys.length;i++){if(s.saved[i]===null)localStorage.removeItem(s.keys[i]);else localStorage.setItem(s.keys[i],s.saved[i])}return s.keys.every((k,i)=>localStorage.getItem(k)===s.saved[i])})()")
                except Exception:
                    report['cleanup'].append('Profile restore unknown; private checkpoint retained')
            if not report['cleanup']:
                try:
                    await ev("(()=>{const s=__nativeAdapt;if(SageMiniPlayback.prototype.start!==s.startObserver)throw Error('Observer owner changed');SageMiniPlayback.prototype.start=s.originalStart;return true})()")
                    await ev("(()=>{const s=__nativeAdapt;s.done=true;if(s.endListener)videoPlane.removeEventListener('ended',s.endListener);if(window.fetch===s.fetch)window.fetch=s.realFetch;delete window.__nativeAdapt;return true})()")
                except Exception:
                    report['cleanup'].append('Observer restore unknown')
        await owner.close()
        report['passed'] = report['passed'] and not report['cleanup']
        save()
    return dict(passed=report['passed'], rows=len(report['rows']))


W.evaluate = evaluate
args = SimpleNamespace(interface_ip='192.168.10.66', phone_ip='192.168.10.107', udid=None, page_id=None,
                       verify_usb_disconnected=False, expression_file=Trigger(), menu_check=False, screenshot=None)


async def run():
    async def attached(rsd, data):
        await W.inspect(rsd, data, args)
    await W.probe(args, report, on_rsd=attached)


logging.getLogger('pymobiledevice3').setLevel(logging.CRITICAL)
try:
    asyncio.run(asyncio.wait_for(run(), min(660, (deadline-datetime.now(timezone.utc)).total_seconds()-30)))
except Exception as error:
    report.update(passed=False, errorType=type(error).__name__, error=str(error)[:250] if isinstance(error,(RuntimeError,ValueError)) else 'Observation unavailable; no replay')
finally:
    W.evaluate = original
    save()
print(json.dumps(dict(passed=report['passed'], rows=len(report['rows']), report=str(path), error=report.get('error'), cleanup=report['cleanup'])), flush=True)
raise SystemExit(0 if report['passed'] else 1)
