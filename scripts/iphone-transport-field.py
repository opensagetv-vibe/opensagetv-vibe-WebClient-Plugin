"""Bounded physical iPhone startup/seek comparison; exact phone, no input replay.

Uses the normal settings Save and timeline/public stock controls. Synthetic
setup/slider events and real BLE autoplay activation are reported separately.
Never changes Core, network settings, recordings or policy clocks. Restores
the exact saved browser profiles and stops only the generated owned fixture.
"""
import argparse, asyncio, importlib.util, json, logging, sys, time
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
p.add_argument('--modes', default='hls,native,mpegts,websocket')
p.add_argument('--deadline-utc', required=True)
p.add_argument('--kbps', type=int, default=2000)
p.add_argument('--bitrates', default='', help='Optional comma-separated test rates (maximum three), using normal saved settings')
p.add_argument('--buffered', action='store_true', help='Also measure one ordinary browser seek into actual retained future media')
p.add_argument('--natural-eof', action='store_true', help='Observe the real canonical recording tail after the final seek; no ended/clock injection')
p.add_argument('--live-rate', action='store_true', help='Change the normal bitrate control during playback, then restore the selected fixed rate')
a = p.parse_args()
modes = a.modes.split(',')
assert modes and all(m in ('hls', 'native', 'mpegts', 'websocket') for m in modes)
assert 250 <= a.kbps <= 8000
bitrates = [int(v) for v in a.bitrates.split(',')] if a.bitrates else [a.kbps]
assert 1 <= len(bitrates) <= 3 and all(250 <= v <= 8000 for v in bitrates)
deadline = datetime.fromisoformat(a.deadline_utc.replace('Z', '+00:00'))
assert deadline.tzinfo and 0 < (deadline - datetime.now(timezone.utc)).total_seconds() <= 14400
identity = '123c8282e1ee'
fixture = 20905
out = (ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-127')
out.mkdir(parents=True, exist_ok=True)
stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
path = out / (stamp + '-iphone-transport.json')
private = out / (stamp + '-profiles.private.json')
report = dict(passed=False, physicalPhone=True, physicalFingerGesture=False,
              measuredPhysicalWan=False, rows=[], cleanup=[], inputReplayed=False,
              deadlineUtc=deadline.isoformat(), settingsKbps=a.kbps, testBitratesKbps=bitrates)


def save():
    path.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')


def mcp(action, **values):
    return C.request(cfg, '/v1/control', dict(action=action, **values), mcp=True, timeout=12)


def guard(owned=False):
    activity = C.activity(cfg)
    if activity['recordingCount'] or activity['connectedClientCount'] or mcp('ui.list')['contexts'] != [identity]:
        raise RuntimeError('Preserve unrelated recording/client activity')
    state = mcp('ui.state', context=identity)
    if owned and state.get('fullyLoaded') and state.get('media', {}).get('mediaFileId') != fixture:
        raise RuntimeError('Preserve changed phone source')
    return state


original = W.evaluate


class Trigger:
    def read_text(self, **_):
        return '__IPHONE_TRANSPORT_FIELD__'


async def evaluate(session, expression):
    if expression != '__IPHONE_TRANSPORT_FIELD__':
        return await original(session, expression)
    owner = InputOwner('192.168.10.113', (BRIDGE / 'build/native-inspector/token.txt').read_text().strip())
    installed = changed = watched = client_changed = False
    closing = False

    async def ev(code):
        if not closing and (deadline - datetime.now(timezone.utc)).total_seconds() < 90:
            raise RuntimeError('User deadline: reserve restoration time')
        return await original(session, code)

    async def sample():
        return await ev("(()=>{const v=videoPlane,s=__phoneTransport,p=s.player?.snapshot()||{};return{time:v.currentTime,frames:s.frames,frameTime:s.frameTime,producer:p.id||'',ahead:p.ahead,startSeconds:p.startSeconds,absoluteMs:p.timeMs,paused:v.paused,ready:v.readyState,width:v.videoWidth,height:v.videoHeight,error:v.error?.code||null,blocked:!autoplayBtn.hidden,source:!!v.currentSrc,native:!!v.currentSrc&&!v.currentSrc.startsWith('blob:'),changed:v.currentSrc!==s.before,seeking:v.seeking,timeline:timelinePhase.textContent,slider:{value:Number(seekRange.value),disabled:seekRange.disabled,max:Number(seekRange.max)},stats:stats.textContent.slice(0,3000)}})()")

    async def wait(predicate, label, seconds=45):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            value = await sample()
            if value['error']:
                raise RuntimeError('Video error: ' + label)
            if predicate(value):
                return value
            await asyncio.sleep(.1)
        report['last'] = value
        save()
        raise RuntimeError('Timed out ' + label + '; no ordered control replay')

    async def stop_owned():
        nonlocal watched
        state = await asyncio.to_thread(guard, True)
        if state.get('fullyLoaded') or state.get('loading'):
            # One control only; no retry if the response is uncertain.
            watched = False
            r = await asyncio.to_thread(mcp, 'media.control', context=identity, operation='stop')
            if not r.get('accepted'):
                raise RuntimeError('Owned Stop not accepted')
        await wait(lambda s: s['paused'] and s['ready'] == 0, 'owned decoder release', 20)

    async def profile(mode=None, restore=False):
        nonlocal changed
        if not restore:
            await ev("(()=>{const s=__phoneTransport;s.selected=SageMiniStreaming.normalize({...s.original,player:" + json.dumps(mode) + ",videoMode:'transcode',encoder:'auto',videoKbps:" + str(a.kbps) + ",resolution:'480',adaptiveQuality:false,runtimeBitrateControl:false});return true})()")
        await ev("(()=>{const s=__phoneTransport,v=" + ('s.original' if restore else 's.selected') + ";for(const k of Object.keys(SageMiniStreaming.DEFAULTS)){const e=document.getElementById('stream_'+k);if(e){if(e.type==='checkbox')e.checked=!!v[k];else e.value=String(v[k])}}if(saveStreaming.disabled)throw Error('Save busy');saveStreaming.click();return true})()")
        changed = not restore
        end = time.monotonic() + 20
        while time.monotonic() < end:
            done = await ev("(()=>{const s=__phoneTransport;return!saveStreaming.disabled&&JSON.stringify(SageMiniStreaming.normalize(JSON.parse(localStorage.getItem(s.keys[0])||'{}')))===JSON.stringify(" + ('s.original' if restore else 's.selected') + ")})()")
            if done:
                return
            await asyncio.sleep(.15)
        raise RuntimeError('Settings Save outcome unknown')

    try:
        if (await asyncio.to_thread(guard)).get('fullyLoaded'):
            raise RuntimeError('Start with stopped phone playback')
        info = await asyncio.to_thread(mcp, 'media.resolve_exact_path', path='/var/media/OpenSageTV_Vibe_Tests/VibeCaptionTest-1080i-CEA608-90s-2s.ts')
        if info.get('mediaFileId') != fixture:
            raise RuntimeError('Canonical generated fixture changed')
        checkpoint = await ev("(()=>{if(document.visibilityState!=='visible'||window.__phoneTransport||videoPlane.readyState)throw Error('Require stopped visible phone');const s=window.__phoneTransport={done:false,frames:0,frameTime:null,before:'',keys:['sagetvWebStreaming.v1','sagetvWebMiniClientSettings.v1','sagetvWebCaptionAuthority.v1']};s.saved=s.keys.map(k=>localStorage.getItem(k));s.original=SageMiniStreaming.normalize(JSON.parse(s.saved[0]||'{}'));const cb=(now,m)=>{if(!s.done){s.frames++;s.frameTime=m.mediaTime;videoPlane.requestVideoFrameCallback(cb)}};videoPlane.requestVideoFrameCallback(cb);return{keys:s.keys,saved:s.saved,original:s.original}})()")
        installed = True
        await ev("(()=>{const s=__phoneTransport;s.ended=0;s.endListener=()=>s.ended++;videoPlane.addEventListener('ended',s.endListener);return true})()")
        await ev("(()=>{const s=__phoneTransport;s.originalStart=SageMiniPlayback.prototype.start;s.startObserver=function(...a){s.player=this;return s.originalStart.apply(this,a)};SageMiniPlayback.prototype.start=s.startObserver;return true})()")
        private.write_text(json.dumps(checkpoint), encoding='utf-8')
        # Adaptation belongs to the client profile, NOT Streaming.DEFAULTS.
        # Disable it through its normal control so each fixed-rate sample
        # really starts at the requested rate, not the conservative seed.
        client_changed = True
        await ev("(()=>{const s=__phoneTransport;s.client=SageMiniCore.normalizeSettings(JSON.parse(s.saved[1]||'{}'));automaticBitrateAdjustment.value='off';automaticBitrateAdjustment.dispatchEvent(new Event('change',{bubbles:true}));return true})()")
        end = time.monotonic() + 20
        while not await ev("!saveStreaming.disabled&&!SageMiniCore.normalizeSettings(JSON.parse(localStorage.getItem('sagetvWebMiniClientSettings.v1')||'{}')).adaptiveQuality"):
            if time.monotonic() > end:
                raise RuntimeError('Fixed-rate client profile outcome unknown')
            await asyncio.sleep(.15)
        for bitrate, mode in [(rate, mode) for rate in bitrates for mode in modes]:
            a.kbps = bitrate
            report['phase'] = 'configure-' + mode
            save()
            await profile(mode)
            await ev("(()=>{const s=__phoneTransport;s.before=videoPlane.currentSrc;s.frames=0;s.frameTime=null;s.ended=0;return true})()")
            row = dict(selectedMode=mode, settingsKbps=bitrate, startup={}, seeks=[])
            report['rows'].append(row)
            if not (await asyncio.to_thread(mcp, 'media.clear_watched', media_id=fixture, confirm='true')).get('ok'):
                raise RuntimeError('Generated fixture reset not accepted')
            began = time.monotonic()
            watched = True
            receipt = await asyncio.to_thread(mcp, 'media.watch', context=identity, media_id=fixture, wait_ms=0)
            row['startup']['apiAcceptedMs'] = round((time.monotonic() - began) * 1000, 1)
            if not receipt.get('accepted'):
                raise RuntimeError('Watch not accepted')
            activated = False
            while time.monotonic() - began < 60:
                first = await sample()
                if first['blocked'] and not activated:
                    activated = True
                    await ev('autoplayBtn.focus();true')
                    await owner.arm()
                    await owner.send('key', key='enter')
                    await owner.close()
                if first['frames'] > 0 and first['ready'] >= 2 and not first['paused']:
                    break
                await asyncio.sleep(.08)
            else:
                raise RuntimeError('No actual new startup frame')
            row['startup'].update(firstFrameMs=round((time.monotonic() - began) * 1000, 1), realBleActivation=activated, sample=first)
            row['actualNative'] = first['native']
            if mode == 'native' and not first['native']:
                raise RuntimeError('Native setting did not use native decoder')
            await wait(lambda s: s['frames'] > first['frames'] + 10 and s['time'] > first['time'] + .3, 'startup sustained frames')
            state = await sample()
            output = await asyncio.to_thread(C.request, cfg, '/SageTVWebPlayer/api/hls?session=' + state['producer'])
            effective = output.get('streamSettings', {}).get('effective', {})
            row['encodedOutput'] = dict(targetKbps=effective.get('videoTargetKbps'), encoder=output.get('encoder'),
                                        hardware=output.get('hardware'), hardwareDecode=output.get('hardwareDecode'), hardwareFilters=output.get('hardwareFilters'),
                                        firstSegmentMs=output.get('firstSegmentMs'), sourceProbeMs=output.get('sourceProbeMs'),
                                        sourceProbeCacheHit=output.get('sourceProbeCacheHit'), hardwareProbeCacheHit=output.get('hardwareProbeCacheHit'),
                                        startupPhases=output.get('startupPhases'))
            if row['encodedOutput']['targetKbps'] != bitrate:
                raise RuntimeError('Actual fixed encoder target differs from test setting')
            for target, method in [(10, 'stock'), (60, 'stock'), (20, 'browser')]:
                await asyncio.to_thread(guard, True)
                before = await sample()
                await ev('__phoneTransport.before=videoPlane.currentSrc;true')
                began = time.monotonic()
                if method == 'stock':
                    accepted = await asyncio.to_thread(mcp, 'media.seek', context=identity, target_ms=target * 1000)
                    if not accepted.get('accepted'):
                        raise RuntimeError('Seek not accepted')
                else:
                    await ev("(()=>{if(seekRange.disabled)throw Error('Timeline disabled');seekRange.value='20';seekRange.dispatchEvent(new Event('input',{bubbles:true}));seekRange.dispatchEvent(new Event('change',{bubbles:true}));return true})()")
                api_ms = round((time.monotonic() - began) * 1000, 1)
                while time.monotonic() - began < 45:
                    after = await sample()
                    state = await asyncio.to_thread(guard, True)
                    raw = state.get('rawMediaTimeMs', -1)
                    # Public server clock acceptance can precede replacement
                    # pictures. Require the production presented-position label
                    # and a new source/frame, not just any old advancing frame.
                    import re
                    match = re.search(r'Displayed ([0-9:]+)', after['timeline'])
                    displayed = 0
                    if match:
                        for component in match[1].split(':'):
                            displayed = displayed * 60 + int(component)
                    picture = after['changed'] and after['frameTime'] is not None and after['frameTime'] >= .05
                    if not after['changed'] and after['frameTime'] is not None:
                        picture = abs(after['frameTime'] - target) < 2
                    if picture and match and target <= displayed < target + 4 and after['frames'] > before['frames'] + 2 and not after['paused'] and not after['seeking'] and after['ready'] >= 2 and target * 1000 <= raw < target * 1000 + 5000:
                        break
                    await asyncio.sleep(.1)
                else:
                    row['failedSeek'] = dict(target=target, method=method, sample=after, nativeState=state)
                    raise RuntimeError('No actual target seek frame')
                timing = dict(targetSeconds=target, method=method, controlMs=api_ms,
                              targetFrameWitnessMs=round((time.monotonic() - began) * 1000, 1),
                              rawFileTimeMs=raw, sourceReplaced=after['changed'], sample=after)
                row['seeks'].append(timing)
                print(json.dumps(dict(mode=mode, **{k: v for k, v in timing.items() if k != 'sample'})), flush=True)
                save()
                await asyncio.sleep(.4)
            if a.live_rate:
                row['liveRateChanges'] = []
                for live_rate in (max(250, bitrate//2), bitrate):
                    before_rate = await sample()
                    await ev('__phoneTransport.before=videoPlane.currentSrc;__phoneTransport.frameTime=null;true')
                    began = time.monotonic()
                    await ev("(()=>{const e=document.getElementById('stream_videoKbps');if(e.disabled)throw Error('Bitrate control disabled');e.value="+str(live_rate)+";e.dispatchEvent(new Event('input',{bubbles:true}));return true})()")
                    changed_rate = await wait(lambda s: s['producer'] != before_rate['producer'] and s['changed'] and s['frameTime'] is not None and .05 <= s['frameTime'] < 4 and s['frames'] > before_rate['frames'] + 5 and s['ready'] >= 2 and not s['paused'] and s.get('absoluteMs',0) >= before_rate['absoluteMs']-2000, 'normal live bitrate control replacement pictures', 45)
                    status = await asyncio.to_thread(C.request, cfg, '/SageTVWebPlayer/api/hls?session=' + changed_rate['producer'])
                    target = status.get('streamSettings',{}).get('effective',{}).get('videoTargetKbps')
                    if target != live_rate:
                        raise RuntimeError('Live bitrate control did not reach the requested encoder target')
                    row['liveRateChanges'].append(dict(requestedKbps=live_rate, actualTargetKbps=target,
                                                       replacementPictureMs=round((time.monotonic()-began)*1000,1),
                                                       before=before_rate, after=changed_rate))
                    save()
            if a.buffered:
                buffered = await wait(lambda s: s.get('ahead', 0) >= 9 and not s['paused'], 'actual future media reserve', 40)
                target = int(buffered['absoluteMs']/1000) + 5
                await ev('__phoneTransport.before=videoPlane.currentSrc;true')
                began = time.monotonic()
                await ev("(()=>{if(seekRange.disabled)throw Error('Timeline disabled');seekRange.value="+str(target)+";seekRange.dispatchEvent(new Event('input',{bubbles:true}));seekRange.dispatchEvent(new Event('change',{bubbles:true}));return true})()")
                after = await wait(lambda s: s['frames'] > buffered['frames'] + 2 and target*1000 <= s.get('absoluteMs',-1) < (target+3)*1000 and not s['paused'] and not s['seeking'] and s['ready'] >= 2, 'actual buffered seek pictures', 40)
                native = await asyncio.to_thread(guard, True)
                raw = native.get('rawMediaTimeMs', -1)
                if not target*1000 <= raw < (target+5)*1000:
                    raise RuntimeError('Buffered seek server clock did not agree')
                row['bufferedSeek'] = dict(targetSeconds=target, reserveBeforeSeconds=buffered['ahead'],
                                           targetFrameWitnessMs=round((time.monotonic()-began)*1000,1),
                                           sourceReplaced=after['changed'], producerUnchanged=after['producer']==buffered['producer'],
                                           before=buffered, after=after)
                print(json.dumps(dict(mode=mode, bitrate=bitrate, bufferedSeekMs=row['bufferedSeek']['targetFrameWitnessMs'], producerUnchanged=row['bufferedSeek']['producerUnchanged'])), flush=True)
            if a.natural_eof:
                end = time.monotonic() + 105
                while time.monotonic() < end:
                    tail = await ev("({ended:__phoneTransport.ended,time:videoPlane.currentTime,error:videoPlane.error?.code||null,message:osdMessage.textContent})")
                    if tail['error']:
                        raise RuntimeError('Actual decoder error near recording EOF')
                    if tail['ended']:
                        await asyncio.sleep(1)
                        terminal = await ev("({ended:__phoneTransport.ended,message:osdMessage.textContent,captionLength:localCaptions.textContent.trim().length})")
                        if 'Buffering' in terminal['message']:
                            raise RuntimeError('Recording EOF left buffering spinner')
                        row['naturalEofAfterSeek'] = dict(passed=True, actualNative=mode=='native', sample=tail, terminal=terminal)
                        print('PASS actual '+mode+' recording EOF after seek', flush=True)
                        break
                    await asyncio.sleep(.3)
                else:
                    row['eofLast'] = tail
                    raise RuntimeError('Actual recording ended event not observed')
            await stop_owned()
            row['passed'] = True
            print(json.dumps(dict(mode=mode, firstFrameMs=row['startup']['firstFrameMs'], passed=True)), flush=True)
            save()
        report['passed'] = True
    finally:
        closing = True
        if installed:
            if watched:
                try:
                    await stop_owned()
                except Exception:
                    report['cleanup'].append('Owned Stop uncertain; no replay')
            if changed:
                try:
                    await profile(restore=True)
                except Exception:
                    report['cleanup'].append('Streaming profile restore uncertain; private checkpoint retained')
            if client_changed:
                try:
                    await ev("(()=>{const s=__phoneTransport;automaticBitrateAdjustment.value=!s.client.adaptiveQuality?'off':s.original.runtimeBitrateControl?'inplace':'switching';automaticBitrateAdjustment.dispatchEvent(new Event('change',{bubbles:true}));return true})()")
                    end = time.monotonic() + 20
                    while not await ev("!saveStreaming.disabled&&SageMiniCore.normalizeSettings(JSON.parse(localStorage.getItem('sagetvWebMiniClientSettings.v1')||'{}')).adaptiveQuality===__phoneTransport.client.adaptiveQuality"):
                        if time.monotonic() > end:
                            raise RuntimeError('Client adaptation restoration unknown')
                        await asyncio.sleep(.15)
                except Exception:
                    report['cleanup'].append('Client adjustment restore uncertain; private checkpoint retained')
            if not report['cleanup']:
                try:
                    await ev("(()=>{const s=__phoneTransport;if(SageMiniPlayback.prototype.start!==s.startObserver)throw Error('Observer owner changed');SageMiniPlayback.prototype.start=s.originalStart;if(s.endListener)videoPlane.removeEventListener('ended',s.endListener);return true})()")
                    report['profilesRestored'] = await ev("(()=>{const s=__phoneTransport;for(let i=0;i<s.keys.length;i++){if(s.saved[i]===null)localStorage.removeItem(s.keys[i]);else localStorage.setItem(s.keys[i],s.saved[i])}s.done=true;delete window.__phoneTransport;return s.keys.every((k,i)=>localStorage.getItem(k)===s.saved[i])})()")
                except Exception:
                    report['cleanup'].append('Exact browser profile restoration unknown')
        await owner.close()
        report['passed'] = report['passed'] and not report['cleanup']
        save()
    return dict(passed=report['passed'], rows=len(report['rows']))


W.evaluate = evaluate
args = SimpleNamespace(interface_ip='192.168.10.66', phone_ip='192.168.10.107', udid=None,
                       page_id=None, verify_usb_disconnected=False, expression_file=Trigger(), menu_check=False, screenshot=None)


async def run():
    async def attached(rsd, data):
        await W.inspect(rsd, data, args)
    await W.probe(args, report, on_rsd=attached)


logging.getLogger('pymobiledevice3').setLevel(logging.CRITICAL)
try:
    asyncio.run(asyncio.wait_for(run(), min(900, (deadline - datetime.now(timezone.utc)).total_seconds() - 30)))
except Exception as error:
    report.update(passed=False, errorType=type(error).__name__, error=str(error)[:250] if isinstance(error, (RuntimeError, ValueError)) else 'Observation unavailable; no replay')
finally:
    W.evaluate = original
    save()
print(json.dumps(dict(passed=report['passed'], rows=len(report['rows']), report=str(path), error=report.get('error'), cleanup=report['cleanup'])), flush=True)
raise SystemExit(0 if report['passed'] else 1)
