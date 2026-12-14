"""WEB-158 real Chromium/WebKit NVENC ownership, outage and admission gates.

Runs only on commissioned225; exact disposable identities and normal playback
APIs. Passive browser accessors, no mocked decoder/ACK. No Core/INI edits.
"""
import argparse
import base64
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shlex
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from playwright.sync_api import sync_playwright

p=argparse.ArgumentParser();p.add_argument('--run-ubuntu225',action='store_true')
p.add_argument('--android-stage',type=Path);p.add_argument('--engines',default='chromium,webkit')
p.add_argument('--with-load',action='store_true')
p.add_argument('--concurrent-only',action='store_true',help='Affected owner/rate/seek rows only; retain separately passed outage gates')
a=p.parse_args();assert a.run_ubuntu225
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('c',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C);cfg=C.configuration('ubuntu_gpu')
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-158');out.mkdir(parents=True,exist_ok=True)
stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());target=out/(stamp+'-extended.json')
r={'task':'WEB-158','passed':False,'physicalPhone':False,'actors':[],'isolatedFaults':not a.concurrent_only}
actors=[];pool=ThreadPoolExecutor(max_workers=2);site=None;push_tokens=[]
stack=ExitStack()
load_streams=None

def pump(seconds):
    end=time.monotonic()+seconds
    while time.monotonic()<end:
        live=next((v['page'] for v in actors if not v['page'].is_closed()),None)
        if live:live.wait_for_timeout(min(100,max(1,int((end-time.monotonic())*1000))))
        else:time.sleep(min(.1,max(0,end-time.monotonic())))

def call(path,values=None,mcp=False):
    future=pool.submit(C.request,cfg,path,values,mcp=mcp)
    while not future.done():pump(.05)
    return future.result()

def mcp(action,**values):return call('/v1/control',dict(action=action,**values),mcp=True)
def controllers():return json.loads(mcp('plugin.adaptive_test',plugin_id='SageTVFFmpegPluginLinux',operation='status')['sessions'])
def controller(token):return next(v for v in controllers() if v['sessionId']==token)

def override(token,rate):
    current=wait(lambda:controller(token) if controller(token).get('eligible') and controller(token).get('reportAgeMs',99999)<10000 else None,35)
    r.setdefault('overrideRequests',[]).append({'sessionId':token,'targetKbps':rate,'before':current})
    return mcp('plugin.adaptive_test',plugin_id='SageTVFFmpegPluginLinux',operation='override',
        session_id=token,expected_revision=str(current['revision']),target_kbps=str(rate),lease_seconds='180',confirm='true')

def state(actor):return actor['page'].evaluate('__extendedSnapshot()')
def timeline(actor):return actor['page'].evaluate('__extendedTimeline()')
def wait(test,seconds=45):
    end=time.monotonic()+seconds
    while True:
        value=test()
        if value:return value
        assert time.monotonic()<end,'Bounded actual consumer observation failed'
        pump(.25)

def encoder(ssh,actor):
    token=state(actor)['id'];assert re.fullmatch('[0-9a-f]{32}',token)
    prefix='docker exec '+shlex.quote(cfg['unraid_container_name'])+' '
    rows=C.remote(ssh,prefix+'ps -eo pid,comm,args').splitlines()
    matches=[int(v.split(None,2)[0]) for v in rows if len(v.split(None,2))==3 and
        v.split(None,2)[1]=='ffmpeg.real' and '/'+token+'/progress.log' in v]
    assert len(matches)==1,'Missing exact owned encoder'
    text=C.remote(ssh,prefix+'cat /proc/'+str(matches[0])+'/stat').rsplit(')',1)[1].split()
    return {'pid':matches[0],'startTicks':text[19]}

def packet_rate(ssh,actor):
    token=state(actor)['id'];assert re.fullmatch('[0-9a-f]{32}',token)
    directory='/tmp/sagetv-webplayer-hls/'+token
    prefix='docker exec '+shlex.quote(cfg['unraid_container_name'])+' '
    files=C.remote(ssh,prefix+'find '+directory+' -maxdepth 1 -name "seg_*.ts" -type f').splitlines()
    packet=json.loads(C.remote(ssh,prefix+'/opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffprobe '
        '-v error -select_streams v:0 -show_entries packet=pts_time,duration_time,size -of json '+shlex.quote(sorted(files)[-2])))['packets']
    duration=max(float(v['pts_time'])+float(v.get('duration_time',0)) for v in packet)-min(float(v['pts_time']) for v in packet)
    return round(sum(int(v['size']) for v in packet)*8/1000/duration,3)

def provider(path,values):
    url='http://192.168.10.225:31910'+path+'?'+urlencode(values)
    try:
        with urlopen(Request(url,data=b''),timeout=15) as response:return response.status,json.load(response)
    except HTTPError as error:return error.code,json.load(error)

def close_actor(actor):
    if actor['page'].is_closed():return
    actor['page'].close()
    if actor.get('session'):
        try:call('/SageTVWebPlayer/api/miniclient',{'action':'stop','session':actor['session']})
        except RuntimeError as error:
            if not str(error).startswith('HTTP 404:'):raise
    actor['context'].close();actor['browser'].close()

try:
    activity=C.activity(cfg);r['activityBefore']=activity
    if a.android_stage:
        stage=json.loads(a.android_stage.read_text());assert stage['task']=='TRANSPORT-034'
        assert stage['server']=='192.168.10.225' and stage['serial']=='192.168.10.25:5555'
        assert 0<stage['expiresAtMs']-int(time.time()*1000)<=900000
        # Stock GetConnectedClients can omit software MiniClients. Exact UI
        # ownership plus the fresh parent's decoded-A/V/encoder receipt is
        # authoritative; do not invent one extender from that legacy count.
        assert activity['recordingCount']==0 and activity['connectedClientCount'] in (0,1)
        assert activity['uiContextCount']==1
        assert set(mcp('ui.list')['contexts'])=={stage['context']}
        r['androidStage']={k:stage[k] for k in ('task','server','serial','context','mode','encoderIdentity')}
    else:assert activity['safeToRestart'],'Preserve unrelated playback/recordings'
    site=mcp('plugin.config_get',plugin_id='SageTVFFmpegPluginLinux',setting='stdinctrl.runtime_bitrate_control')['value']
    if site!='true':mcp('plugin.config_set',plugin_id='SageTVFFmpegPluginLinux',setting='stdinctrl.runtime_bitrate_control',expected=site,value='true',confirm='true')
    media=mcp('media.resolve_exact_path',path='/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts')
    # Administrative capacity rejection is tested without exhausting/resetting
    # the physical GPU. Leases never launch encoders and all exact tokens retire.
    attempts=[]
    for index in range(5):
        status,value=provider('/v1/push/reserve',{'minimumKbps':250,'videoKbps':1000,'outputRevision':1,'audioCodec':'aac','audioKbps':128,'audioChannels':'2'})
        attempts.append({'attempt':index+1,'http':status,'accepted':status==200})
        if status==200:push_tokens.append(value['token'])
        else:assert status==409;break
    assert attempts[-1]['http']==409 and 1<=len(push_tokens)<=4
    for token in push_tokens:assert provider('/v1/push/teardown',{'token':token})[0]==200
    push_tokens=[];r['boundedAdmission']=attempts
    pw=stack.enter_context(sync_playwright());ssh=stack.enter_context(C.ssh(cfg))
    if a.with_load:
        assert not a.android_stage,'External load owns a separately idle start'
        worker=Path('/project/code/mim/tests/nvenc_extended_worker.py').read_text()
        load_streams=ssh.exec_command('python3 - --case load',timeout=240)
        load_streams[0].write(worker);load_streams[0].flush();load_streams[0].channel.shutdown_write()
        r['loadWorkerSha256']=hashlib.sha256(worker.encode()).hexdigest()
        pump(2)
    if True:
        for index, engine in enumerate(a.engines.split(',')):
            assert engine in ('chromium','webkit')
            before={v['sessionId'] for v in controllers()}
            identity='da92a86446c'+str(index+1)
            assert identity not in mcp('ui.list')['contexts'],'Test identity already exists'
            browser=getattr(pw,engine).launch(headless=True,**({'executable_path':'/usr/local/bin/vibe-chromium','args':['--no-sandbox']} if engine=='chromium' else {}))
            context=browser.new_context(viewport={'width':1280,'height':900},service_workers='block',
                http_credentials={'username':cfg['web_username'],'password':cfg['web_password']},
                **({'extra_http_headers':{'Authorization':'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()}} if engine=='webkit' else {}))
            page=context.new_page();actor={'engine':engine,'identity':identity,'browser':browser,'context':context,'page':page,'session':None}
            actors.append(actor);record={'engine':engine,'identity':identity,'errors':[]};actor['record']=record;r['actors'].append(record)
            page.on('pageerror',lambda error,record=record:record['errors'].append(str(error)))
            def response(reply,actor=actor):
                if '/api/miniclient' in reply.url and reply.request.method=='POST':
                    try:
                        value=reply.json()
                        if value.get('session') and value.get('clientId','').replace(':','').lower()==actor['identity']:actor['session']=value['session']
                        if value.get('testSessionId'):actor['controller']=value['testSessionId']
                    except Exception:pass
            page.on('response',response)
            def script(route):
                reply=route.fetch(headers={**route.request.headers,'Authorization':'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()})
                raw=reply.body();assert raw==(ROOT/'src/main/webapp/js/miniclient.js').read_bytes()
                before,after=raw.decode().rsplit('})();',1)
                route.fulfill(response=reply,body=before+'window.__extendedSnapshot=()=>playback.snapshot();window.__extendedTimeline=()=>timeline.state;window.__extendedLogs=()=>logs;\n})();'+after)
            page.route('**/js/miniclient.js?*',script)
            page.add_init_script("localStorage.setItem('sagetvWebMiniClientId',"+json.dumps(identity.upper())+");localStorage.setItem('sagetvWebCaptionAuthority.v1',JSON.stringify({mode:'stv'}));localStorage.setItem('sagetvWebStreaming.v1',JSON.stringify({player:'hls',videoMode:'transcode',encoder:'auto',videoKbps:4000,resolution:'480',deinterlace:'auto',runtimeBitrateControl:true,allowFallback:true}));localStorage.setItem('sagetvWebMiniClientSettings.v1',JSON.stringify({mute:true,maxBufferSeconds:30,bufferPreset:'auto',adaptiveQuality:true,adaptiveMinimumKbps:250}));")
            page.goto(cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/miniclient.html',wait_until='domcontentloaded')
            wait(lambda:page.evaluate("connectionStatus.textContent.toLowerCase().startsWith('connected')"))
            wait(lambda:identity in mcp('ui.list')['contexts'])
            # Registration precedes loading a usable stock STV. Never enqueue
            # caption/Watch controls against a just-created null VideoFrame.
            wait(lambda:actor.get('session') and call('/SageTVWebPlayer/api/miniclient?action=status&session='+actor['session']).get('connection',{}).get('startupEvents',{}).get('firstFrameCompleted'),60)
            assert mcp('captions.set',context=identity,state='CC1')['ok']
            began=time.monotonic();assert mcp('media.watch',context=identity,media_id=media['mediaFileId'],wait_ms=0)['ok']
            wait(lambda:page.evaluate('videoPlane.videoWidth>0&&videoPlane.currentTime>1&&!videoPlane.paused'),75)
            record['startupObservedMs']=round((time.monotonic()-began)*1000)
            current=state(actor);assert current['delivery']=='hls' and current['status']['encoder']=='h264_nvenc'
            record['startupState']=current
            wait(lambda:page.locator('#localCaptions').text_content().strip(),30)
            record['captionTextAtStart']=page.locator('#localCaptions').text_content()[:500]
            found=wait(lambda:next((v for v in controllers() if v['sessionId'] not in before and v.get('eligible') and v.get('inPlace')),None),40)
            actor['controller']=found['sessionId'];actor['encoder']=encoder(ssh,actor)
            record['encoder']=actor['encoder'];record['initialKbps']=found['observedKbps']
            override(actor['controller'],found['observedKbps'])
            print(json.dumps({'engine':engine,'startedMs':record['startupObservedMs'],'sameProcessReady':True}),flush=True)
        if a.with_load:
            for actor in actors:
                before=state(actor);began=time.monotonic()
                assert mcp('media.seek',context=actor['identity'],target_ms=180000)['ok']
                sought=wait(lambda:state(actor) if state(actor)['id']!=before['id'] and abs(state(actor)['timeMs']-180000)<15000 and state(actor)['element']['videoWidth']>0 and not state(actor)['element']['paused'] else None,60)
                actor['record']['concurrentLoadSeek']={'observedMs':round((time.monotonic()-began)*1000),'timeMs':sought['timeMs'],'gpu':C.remote(ssh,'docker exec '+shlex.quote(cfg['unraid_container_name'])+' nvidia-smi --query-gpu=utilization.gpu,utilization.encoder,memory.used --format=csv,noheader,nounits').strip()}
                actor['encoder']=encoder(ssh,actor)
        # Unique leases apply only to their owner, while every other actual
        # consumer remains advancing at its held independent rate.
        for index, actor in enumerate(actors):
            low=750 if index==0 else 600
            if a.android_stage:
                android_rate=controller(stage['controllerId'])['observedKbps']
                override(stage['controllerId'],android_rate)
            other=[(v,state(v)['timeMs'],controller(v['controller'])['observedKbps']) for v in actors if v is not actor]
            override(actor['controller'],low)
            wait(lambda:timeline(actor).get('runtimeBitrateControl',{}).get('appliedKbps')==low,30)
            before=state(actor);pump(7);after=state(actor)
            assert after['id']==before['id'] and encoder(ssh,actor)==actor['encoder'] and after['timeMs']>before['timeMs']+4000
            actual=packet_rate(ssh,actor);assert low*.65<actual<low*1.35
            for item,clock,rate in other:
                assert state(item)['timeMs']>clock+4000 and controller(item['controller'])['observedKbps']==rate,'Cross-client rate/clock contamination'
            if a.android_stage:
                observed=controller(stage['controllerId'])['observedKbps']
                assert observed==android_rate,'Browser adjustment changed Android target'
                r.setdefault('androidRateIsolation',[]).append({'browser':actor['engine'],'beforeKbps':android_rate,'afterKbps':observed})
            actor['record']['down']={'targetKbps':low,'measuredVideoKbps':actual,'sameEncoder':True,'othersUnchanged':True}
        pump(16)
        for index, actor in enumerate(actors):
            upper=900 if index==0 else 750
            override(actor['controller'],upper)
            wait(lambda:timeline(actor).get('runtimeBitrateControl',{}).get('appliedKbps')==upper,30)
            pump(7);assert encoder(ssh,actor)==actor['encoder']
            actual=packet_rate(ssh,actor);assert upper*.65<actual<upper*1.35
            actor['record']['up']={'targetKbps':upper,'measuredVideoKbps':actual,'sameEncoder':True}
        if a.android_stage:
            # Parent owns Android preferences/power/decoded-A/V verification.
            r['androidAfterPair']=mcp('ui.state',context=stage['context'])
        for actor in actors:
            if a.concurrent_only:
                old=state(actor)['id'];began=time.monotonic()
                assert mcp('media.seek',context=actor['identity'],target_ms=120000)['ok']
                sought=wait(lambda:state(actor) if state(actor)['id']!=old and abs(state(actor)['timeMs']-120000)<15000 and state(actor)['element']['videoWidth']>0 and not state(actor)['element']['paused'] else None,60)
                actor['record']['seek']={'targetMs':120000,'observedMs':round((time.monotonic()-began)*1000),'timeMs':sought['timeMs'],'actual':sought['delivery']}
                wait(lambda:actor['page'].locator('#localCaptions').text_content().strip(),30)
                actor['record']['captionTextAfterSeek']=actor['page'].locator('#localCaptions').text_content()[:500]
                assert not actor['record']['errors'],actor['record']['errors']
                print(json.dumps({'engine':actor['engine'],'concurrentRateAndSeekPassed':True}),flush=True)
                continue
            before=state(actor);other=[(v,state(v)['timeMs']) for v in actors if v is not actor]
            rejected=[];deadline=time.monotonic()+40
            actor['record']['networkTrace']=[]
            def network_reply(response,actor=actor):
                if '/hls/' in response.url:
                    actor['record']['networkTrace'].append({'atMs':round(time.time()*1000),'kind':'playlist' if '.m3u8' in response.url else 'segment','http':response.status})
                    actor['record']['networkTrace']=actor['record']['networkTrace'][-400:]
            actor['page'].on('response',network_reply)
            def outage(route):
                rejected.append({'atMs':round(time.time()*1000),'kind':'segment' if route.request.url.endswith('.ts') else 'playlist'})
                route.abort('connectionfailed')
            actor['page'].route('**/hls/**',outage)
            pump(40);during=state(actor);actor['page'].unroute('**/hls/**',outage)
            actor['record']['deliveryRestoredAtMs']=round(time.time()*1000)
            actor['record']['blockedRequests']=rejected
            assert rejected,'No actual media request was blocked'
            recovered=wait(lambda:state(actor) if state(actor)['timeMs']>during['timeMs']+4000 and not state(actor)['element']['paused'] else None,75)
            for item,clock in other:assert state(item)['timeMs']>clock+35000,'Other client stalled during isolated media outage'
            actor['record']['outage']={'blockedRequests':len(rejected),'durationSeconds':40,'beforeMs':before['timeMs'],'duringMs':during['timeMs'],'recoveredMs':recovered['timeMs'],'sameProducer':recovered['id']==before['id'],'recoveries':recovered.get('recoveries')}
            offline_before=state(actor)
            actor['context'].set_offline(True);pump(10);actor['context'].set_offline(False)
            reconnected=wait(lambda:state(actor) if actor['page'].evaluate("connectionStatus.textContent.toLowerCase().startsWith('connected')") and state(actor)['timeMs']>offline_before['timeMs']+4000 and not state(actor)['element']['paused'] else None,75)
            actor['record']['offlineReconnect']={'seconds':10,'beforeMs':offline_before['timeMs'],'afterMs':reconnected['timeMs'],'connected':True}
            began=time.monotonic();assert mcp('media.seek',context=actor['identity'],target_ms=120000)['ok']
            old=recovered['id']
            sought=wait(lambda:state(actor) if state(actor)['id']!=old and abs(state(actor)['timeMs']-120000)<15000 and state(actor)['element']['videoWidth']>0 and not state(actor)['element']['paused'] else None,60)
            actor['record']['seek']={'targetMs':120000,'observedMs':round((time.monotonic()-began)*1000),'timeMs':sought['timeMs'],'actual':sought['delivery']}
            wait(lambda:actor['page'].locator('#localCaptions').text_content().strip(),30)
            actor['record']['captionTextAfterSeek']=actor['page'].locator('#localCaptions').text_content()[:500]
            assert not actor['record']['errors'],actor['record']['errors']
            print(json.dumps({'engine':actor['engine'],'outageRecovered':True,'seekPassed':True}),flush=True)
        r['passed']=True
except Exception as error:
    r['failure']=type(error).__name__+': '+str(error)[:1500]
    target.write_text(json.dumps(r,indent=2)+'\n')
    for actor in actors:
        if not actor['page'].is_closed():
            try:actor['record']['failureState']=state(actor);actor['record']['failureLogs']=actor['page'].evaluate('__extendedLogs()');actor['page'].screenshot(path=out/(stamp+'-'+actor['engine']+'-failure.png'))
            except Exception:pass
finally:
    r['cleanupErrors']=[]
    for actor in reversed(actors):
        try:
            if actor.get('controller'):
                selected=next((v for v in controllers() if v['sessionId']==actor['controller']),None)
                if selected:mcp('plugin.adaptive_test',plugin_id='SageTVFFmpegPluginLinux',operation='clear',session_id=actor['controller'],expected_revision=str(selected['revision']),confirm='true')
            close_actor(actor)
        except Exception as error:r['cleanupErrors'].append(str(error));r['passed']=False
    for token in push_tokens:
        try:assert provider('/v1/push/teardown',{'token':token})[0]==200
        except Exception as error:r['cleanupErrors'].append(str(error));r['passed']=False
    if load_streams:
        try:
            output=load_streams[1].read().decode();error=load_streams[2].read().decode()
            assert load_streams[1].channel.recv_exit_status()==0,error[-1000:]
            load=json.loads(output);r['externalLoad']=load
            assert load['passed'] and not load['cleanupErrors'],load.get('failure')
            scratch=load['scratch'];assert re.fullmatch('/tmp/vibe-nvenc003-[A-Za-z0-9]{8}',scratch)
            prefix='docker exec '+shlex.quote(cfg['unraid_container_name'])+' '
            _,archive,errors=ssh.exec_command(prefix+'tar -C '+shlex.quote(scratch)+' -czf - .',timeout=60)
            with (out/(stamp+'-load-capture.tar.gz')).open('wb') as f:
                while True:
                    block=archive.read(65536)
                    if not block:break
                    f.write(block)
            assert archive.channel.recv_exit_status()==0,errors.read().decode()[-1000:]
            C.remote(ssh,prefix+'rm -r -- '+shlex.quote(scratch));r['loadScratchRetired']=True
        except Exception as error:r['cleanupErrors'].append(str(error));r['passed']=False
    if site is not None:
        try:
            current=mcp('plugin.config_get',plugin_id='SageTVFFmpegPluginLinux',setting='stdinctrl.runtime_bitrate_control')['value']
            if current!=site:mcp('plugin.config_set',plugin_id='SageTVFFmpegPluginLinux',setting='stdinctrl.runtime_bitrate_control',expected=current,value=site,confirm='true')
            r['siteRestored']=True
        except Exception as error:r['cleanupErrors'].append(str(error));r['passed']=False
    if not a.android_stage:
        try:r['finalActivity']=wait(lambda:C.activity(cfg) if C.activity(cfg).get('safeToRestart') else None,90)
        except Exception as error:r['cleanupErrors'].append(str(error));r['passed']=False
    else:
        try:
            expected={v['identity'] for v in actors}
            def retired():
                try:return not (set(mcp('ui.list')['contexts']) & expected)
                except (TimeoutError,URLError) as error:
                    # A read-only observation may time out independently of
                    # successful owned Stop. Never replay Stop/install/seek or
                    # convert unknown to idle; retry this read within90s.
                    r.setdefault('cleanupReadTimeouts',[]).append(type(error).__name__)
                    return False
            wait(retired,90)
            r['ownedBrowserUisRetired']=True
        except Exception as error:r['cleanupErrors'].append(str(error));r['passed']=False
    pool.shutdown(wait=True)
    stack.close()
    target.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({'passed':r['passed'],'failure':r.get('failure'),'report':str(target)}),flush=True)
raise SystemExit(0 if r['passed'] else 1)
