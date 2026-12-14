"""WEB-140 real stock232 host browsers; no physical iPhone/acoustic claim."""
import argparse,base64,hashlib,importlib.util,json,os,subprocess,time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlencode,urljoin,urlparse
from urllib.request import Request,urlopen
from playwright.sync_api import sync_playwright
from bounded_browser_rpc import bounded
from installed_playback_cleanup import observe_final_state

ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--run-stock232',action='store_true');p.add_argument('--run-windows185',action='store_true');p.add_argument('--run-windows176',action='store_true');p.add_argument('--run-wsl176',action='store_true');p.add_argument('--run-amd-linux225',action='store_true');p.add_argument('--run-nv172',action='store_true');p.add_argument('--run-nv172-wsl',action='store_true');p.add_argument('--task',default='');p.add_argument('--engines',default='chromium,webkit');p.add_argument('--modes',default='hls,websocket');p.add_argument('--qsv-budget',action='store_true',help='WEB-141 actual low-rate Source QSV output, not an ACK-only assertion');p.add_argument('--native-windows-browser',action='store_true');args=p.parse_args()
assert all(v in ('chromium','webkit') for v in args.engines.split(','))
assert all(v in ('hls','websocket','mpegts') for v in args.modes.split(','))
nv172=args.run_nv172 or args.run_nv172_wsl
assert sum((args.run_stock232,args.run_windows185,args.run_windows176,args.run_wsl176,args.run_amd_linux225,args.run_nv172,args.run_nv172_wsl))==1,'Explicit exact stock commissioning required'
assert not nv172 or args.task=='WEB-169' and not args.qsv_budget,'Returned NVIDIA requires exact WEB-169 scope'
assert not args.run_amd_linux225 or args.task=='WEB-168' and not args.qsv_budget,'Native Linux RX5500 requires exact WEB-168 scope'
assert not args.run_windows185 or args.task=='WEB-163' and not args.qsv_budget,'Native185 audio requires WEB-163, not another hardware scope'
assert not args.run_windows176 or args.task=='WEB-164' and not args.qsv_budget,'AMD176 audio requires WEB-164'
assert not args.run_wsl176 or args.task=='WEB-164' and not args.qsv_budget,'AMD WSL audio requires explicit WEB-164/VAAPI scope'
assert not args.task or nv172 and args.task=='WEB-169' or args.run_windows185 and args.task=='WEB-163' or (args.run_windows176 or args.run_wsl176) and args.task=='WEB-164' or args.run_amd_linux225 and args.task=='WEB-168'
nativeWindows=args.run_windows185 or args.run_windows176 or args.run_nv172
qualifiedTone=nativeWindows or args.run_wsl176 or args.run_amd_linux225 or args.run_nv172_wsl
assert not args.native_windows_browser or os.name=='nt' and qualifiedTone and args.engines in ('chromium','webkit'),'Native browser audio requires scoped Windows host and one explicit engine'
spec=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C);cfg=C.configuration('windows_nv172' if args.run_nv172 else 'windows_nv172_wsl' if args.run_nv172_wsl else 'ubuntu_amd' if args.run_amd_linux225 else 'windows_amd_wsl' if args.run_wsl176 else 'windows_amd' if args.run_windows176 else 'windows_fixed' if args.run_windows185 else 'vibe')
assert cfg['address']==('192.168.10.172' if nv172 else '192.168.10.225' if args.run_amd_linux225 else '192.168.10.176' if args.run_windows176 or args.run_wsl176 else '192.168.10.185' if args.run_windows185 else '192.168.10.232')
if args.run_amd_linux225:assert cfg.get('server_platform')=='linux-native' and cfg.get('qualification_profile')=='amd-linux225'
identity='da92a86446be';owned=None;page=None;sockets=[];http_resumes=[]
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active')/('WEB-169' if nv172 else 'WEB-168' if args.run_amd_linux225 else 'WEB-164' if args.run_windows176 or args.run_wsl176 else 'WEB-163' if args.run_windows185 else 'WEB-141' if args.qsv_budget else 'WEB-140');out.mkdir(parents=True,exist_ok=True)
report={'passed':False,'physicalPhone':False,'acoustic':False,'rows':[]}
report['browserHost']='native Windows' if args.native_windows_browser else 'unified Linux'
tools=ROOT.parent/'../workspace/opensagetv-vibe-ffmpeg-mim/output/windows-x64'
ffmpeg=str(tools/'ffmpeg.real.exe') if args.native_windows_browser else '/project/output/linux-x64/ffmpeg.real'
ffprobe=str(tools/'ffprobe.exe') if args.native_windows_browser else '/project/output/linux-x64/ffprobe'
def browser_call(call,*values,**options):
    return call(*values,**options) if os.name=='nt' else bounded(call,*values,**options)
controlPool=controlWorker=None
if qualifiedTone:
    # Same qualified thread-owned keep-alive controller as installed-websocket.
    # Avoid a fresh TCP connection for every poll and keep browser events moving
    # during a slow public operation. Never replay an uncertain command.
    from commission_control import CommissionControl
    controlPool=CommissionControl(cfg);controlWorker=ThreadPoolExecutor(max_workers=1)
    def native_request(config,path,values=None,**options):
        began=time.monotonic();future=controlWorker.submit(controlPool.request,config,path,values,**options)
        try:
            while not future.done():
                if page is not None and not page.is_closed():page.wait_for_timeout(50)
                else:time.sleep(.05)
            return future.result()
        finally:
            report.setdefault('controlTimings',[]).append({'action':(values or {}).get('action',path.split('?',1)[0]),'elapsedMs':round((time.monotonic()-began)*1000)})
    C.request=native_request
    report['controlTransport']='thread-owned keep-alive; commands never retried'
def mcp(action,**values):return C.request(cfg,'/v1/control',dict(action=action,**values),mcp=True)
def api(action,values=None):
    params=dict(action=action,session=owned)
    if values is None:return C.request(cfg,'/SageTVWebPlayer/api/miniclient?'+urlencode(params))
    return C.request(cfg,'/SageTVWebPlayer/api/miniclient',dict(params,**values))
def observe(response):
    global owned
    if '/continuous/' in response.url and response.status==200:
        from urllib.parse import parse_qs
        requested=parse_qs(urlparse(response.url).query).get('bstart',['0'])[0]
        http_resumes.append(dict(url=response.url,requested=requested,witness=response.headers.get('x-sagetv-byte-start')))
    if '/api/miniclient' in response.url and response.request.method=='POST':
        try:
            value=response.json()
            if value.get('clientId','').replace(':','').lower()==identity and value.get('session'):owned=value['session']
        except Exception:pass
def wait(test,label,seconds=60):
    until=time.monotonic()+seconds
    while time.monotonic()<until:
        value=test()
        if value:return value
        page.wait_for_timeout(200)
    raise RuntimeError('Bounded wait: '+label)
def picture():return page.evaluate('()=>({...window.__selectedAudioPictures})')
def advancing(state):
    expected=state['session']
    wait(lambda:picture().get('producer')==expected,'presented exact audio producer')
    start=picture();page.wait_for_timeout(2000);end=picture()
    assert end['producer']==start['producer']==expected and end['startSeconds']==start['startSeconds'] and end['width']>0 and not end['paused'] and not end['error'] and end['time']>start['time']+1 and end['frames']>start['frames']+15,(start,end)
    return {'before':start,'after':end}
def settings(expected):
    value=api('streamSettings')
    return value if value.get('active',{}).get('effective',{}).get('audioStreamIndex')==expected else None

def replacement(expected,old,target):
    def selected():
        state=settings(expected)
        if not state or state['session']==old:return None
        frame=picture()
        return state if frame.get('producer')==state['session'] and target<=frame.get('fileTimeMs',-1)<target+15000 else None
    return wait(selected,'presented new audio producer at requested file position')
def audio_count(state):
    token=state['session'];status=C.request(cfg,'/SageTVWebPlayer/api/hls?'+urlencode(dict(session=token)))
    requested_ws=state['active']['requested']['player']=='websocket'
    if status['transport']=='mpegts' and requested_ws:
        page.wait_for_timeout(500)
        report['rows'][-1]['deliveryObservation']=page.evaluate('window.__vibeAudioDelivery()')
        report['rows'][-1]['socketObservation']=[dict(binaryFrames=v['binaryFrames'],sameProducer=token in v['url']) for v in sockets]
        assert status['streamUrl']=='socket/'+token+'/stream.ts'
        actual_ws=any(token in row['url'] and row['binaryFrames']>0 for row in sockets)
        if not actual_ws:
            # Exact-byte cold recovery is consumer evidence, never a WS PASS.
            observed=report['rows'][-1]['deliveryObservation']
            assert args.qsv_budget and observed.get('delivery')=='mpegts' and observed.get('socketHttpFallbackAttempted'),'No actual owned WebSocket media'
            assert any(token in row['url'] for row in sockets),'Recovery changed producer'
            assert any(token in v['url'] and v['requested']==v['witness'] for v in http_resumes),'No browser exact-byte recovery witness'
        report['rows'][-1]['actualDelivery']='websocket' if actual_ws else 'http-ts-cold-socket-recovery'
        media='continuous/'+token+'/stream.ts' # documented same-producer HTTP sample, not an HLS playlist
    elif status['transport']=='mpegts':media='continuous/'+token+'/stream.ts'
    else:media=status['playlistUrl']
    playlist=urljoin(cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/',media)
    assert urlparse(playlist).netloc==urlparse(cfg['web_base_url']).netloc
    headers={'Authorization':'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()}
    with urlopen(Request(playlist,headers=headers),timeout=15) as response:
        if urlparse(playlist).path.endswith('.m3u8'):
            parts=[v for v in response.read(1048576).decode().splitlines() if v and not v.startswith('#')]
            assert parts
            payload=[]
            for part in parts[:4] if args.qsv_budget else parts[:2] if qualifiedTone else parts[:1]:
                uri=urljoin(playlist,part);assert urlparse(uri).netloc==urlparse(playlist).netloc and urlparse(uri).path.startswith(urlparse(playlist).path.rsplit('/',1)[0]+'/')
                with urlopen(Request(uri,headers=headers),timeout=15) as segment:payload.append(segment.read(4194304))
            data=b''.join(payload)
        else:data=response.read(1048576 if qualifiedTone else 524288)
    probe=subprocess.run([ffprobe,'-v','error','-show_entries','stream=index,codec_type,codec_name,width,height:packet=stream_index,pts_time,duration_time,size','-of','json','pipe:0'],input=data,capture_output=True,check=True,timeout=15)
    probed=json.loads(probe.stdout);streams=probed['streams'];audio=[v for v in streams if v['codec_type']=='audio']
    assert len(audio)==1,audio
    observed={'observedAudioStreamCount':len(audio),'audioCodec':audio[0]['codec_name'],'sampleBytes':len(data),'actualDelivery':('websocket' if actual_ws else 'http-ts-cold-socket-recovery') if status['transport']=='mpegts' and requested_ws else 'mpegts' if status['transport']=='mpegts' else 'hls'}
    if qualifiedTone:
        from selected_audio_evidence import selected_tone
        assert status.get('encoder')==('h264_nvenc' if nv172 else 'h264_vaapi' if args.run_wsl176 or args.run_amd_linux225 else 'h264_amf' if args.run_windows176 else 'h264_qsv'),'Require actual selected hardware encode'
        expected=1000 if state['active']['effective']['audioStreamIndex']==1 else 440
        decoded=subprocess.run([ffmpeg,'-nostdin','-v','error','-i','pipe:0','-map','0:a:0','-t','4','-vn','-ac','1','-ar','48000','-f','f32le','pipe:1'],input=data,capture_output=True,check=True,timeout=20)
        observed['actualSelectedTone']=selected_tone(decoded.stdout,expected)
        assert observed['actualSelectedTone']['passed'],'Actual selected encoded audio tone differs from its label'
    if args.qsv_budget:
        assert 'qsv' in json.dumps(state['active']['effective']).lower(),'Actual QSV path required'
        packets=[p for p in probed.get('packets',[]) if 'pts_time' in p]
        assert packets,'Actual packet clocks required'
        duration=max(float(p['pts_time'])+float(p.get('duration_time',0)) for p in packets)-min(float(p['pts_time']) for p in packets)
        assert duration>.5,'Packet duration required'
        mux=len(data)*8/duration/1000
        assert 0<mux<1400,'Low target still has old ~2.1Mbps hardware floor'
        video=next(v for v in streams if v['codec_type']=='video')
        assert video['width']==1920 and video['height']==1080,'Source dimensions were silently lowered'
        observed.update(sampleDurationSeconds=duration,observedMuxKbps=round(mux,1),sourceDimensions=[1920,1080],includesAudioAndMux=True)
    return observed
def retire():
    global owned
    # A still-open production page legitimately reconnects after Stop.
    if page is not None and not page.is_closed():browser_call(page.close)
    if owned:
        token=owned;owned=None
        try:C.request(cfg,'/SageTVWebPlayer/api/miniclient',dict(action='stop',session=token))
        except RuntimeError as error:
            if not str(error).startswith('HTTP 404:'):raise
    end=time.monotonic()+90
    while C.activity(cfg).get('safeToRestart') is not True:
        if time.monotonic()>end:raise RuntimeError('Owned client retirement still pending; no takeover')
        time.sleep(.5)
try:
    assert C.activity(cfg).get('safeToRestart') is True,'Preserve active users/recordings'
    media=mcp('media.resolve_exact_path',path=r'V:\OpenSageTV_Vibe_Tests\VibeAudioSelection-ATSC-EN1000-ES440.ts' if nativeWindows else '/var/media/OpenSageTV_Vibe_Tests/VibeAudioSelection-ATSC-EN1000-ES440.ts' if args.run_wsl176 or args.run_amd_linux225 or args.run_nv172_wsl else '/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts')
    assert media.get('mediaFileId')
    with sync_playwright() as pw:
        for engine in args.engines.split(','):
            for mode in args.modes.split(','):
                browser=getattr(pw,engine).launch(headless=True,**({'executable_path':'C:/Program Files/Google/Chrome/Application/chrome.exe' if args.native_windows_browser else '/usr/local/bin/vibe-chromium','args':['--no-sandbox']} if engine=='chromium' else {}))
                context=browser.new_context(viewport={'width':1280,'height':720},service_workers='block',http_credentials={'username':cfg['web_username'],'password':cfg['web_password']},
                    **({'extra_http_headers':{'Authorization':'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()}} if engine=='webkit' else {}))
                page=context.new_page();original_evaluate=page.evaluate
                page.evaluate=lambda *a,**kw:browser_call(original_evaluate,*a,**kw)
                def passive(route):
                    response=route.fetch(headers={**route.request.headers,'Authorization':'Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()})
                    raw=response.body();assert hashlib.sha256(raw).digest()==hashlib.sha256((ROOT/'src/main/webapp/js/miniclient.js').read_bytes()).digest(),'Installed main differs'
                    before,after=raw.decode('utf-8').rsplit('})();',1)
                    route.fulfill(response=response,body=before+'window.__vibeAudioDelivery=()=>{const s=playback.snapshot();return {id:s.id,attached:s.attached,startSeconds:s.startSeconds,delivery:s.delivery,socketHttpFallbackAttempted:s.socketHttpFallbackAttempted,state:s.state}};\n})();'+after)
                page.route('**/js/miniclient.js*',passive)
                page.on('response',observe);sockets=[];http_resumes=[]
                def socket_open(socket):
                    record={'url':socket.url,'binaryFrames':0};sockets.append(record)
                    def receive(data):
                        if isinstance(data,bytes):record['binaryFrames']+=1
                    socket.on('framereceived',receive)
                page.on('websocket',socket_open)
                profile=dict(player=mode,videoMode='transcode',encoder='auto',videoKbps=2000,resolution='480',deinterlace='auto',audioCodec='aac',audioKbps=128,audioChannels='2',audioTrack=-1)
                if nativeWindows:profile.update(encoder='nvenc' if args.run_nv172 else 'amf' if args.run_windows176 else 'qsv')
                if args.run_nv172_wsl:profile.update(encoder='nvenc')
                if args.run_wsl176 or args.run_amd_linux225:profile.update(encoder='vaapi')
                if args.qsv_budget:profile.update(encoder='qsv',videoKbps=550,resolution='source')
                page.add_init_script("localStorage.setItem('sagetvWebMiniClientId','DA92A86446BE');localStorage.setItem('sagetvWebStreaming.v1',"+json.dumps(json.dumps(profile))+");localStorage.setItem('sagetvWebMiniClientSettings.v1',JSON.stringify({mute:true,maxBufferSeconds:20}));")
                try:
                    page.goto(cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/miniclient.html',wait_until='domcontentloaded')
                    # Passive presented-frame metadata avoids the host WebKit
                    # synchronous getVideoPlaybackQuality inspection hang.
                    page.evaluate("""()=>{const v=videoPlane,s=window.__selectedAudioPictures={time:0,width:0,paused:true,error:null,frames:0};
                      v.addEventListener('playing',()=>s.paused=false);v.addEventListener('pause',()=>s.paused=true);
                      v.addEventListener('error',()=>s.error=v.error?.code||'unknown');
                      const frame=(_,m)=>{const p=__vibeAudioDelivery();if(p.attached&&!v.paused&&Math.abs(m.mediaTime-v.currentTime)<.25){s.frames++;s.time=m.mediaTime;s.width=m.width;s.producer=p.id;s.startSeconds=p.startSeconds;s.fileTimeMs=(p.startSeconds+m.mediaTime)*1000;}v.requestVideoFrameCallback(frame)};
                      v.requestVideoFrameCallback(frame)}""")
                    wait(lambda:owned and identity in mcp('ui.list').get('contexts',[]),'exact owned UI')
                    page.wait_for_timeout(1500)
                    mcp('media.clear_watched',media_id=media['mediaFileId'],confirm='true')
                    assert mcp('media.watch',context=identity,media_id=media['mediaFileId'],wait_ms=0).get('ok')
                    wait(lambda:picture()['width']>0 and picture()['time']>1 and not picture()['paused'],'decoded startup',90)
                    row={'engine':engine,'mode':mode};report['rows'].append(row)
                    state=wait(lambda:settings(1),'automatic first track');row['first']=dict(audio_count(state),effective=state['active']['effective'],pictures=advancing(state))
                    selected={'stream_'+key:str(value).lower() if isinstance(value,bool) else value for key,value in dict(profile,audioTrack=2).items()}
                    selected.update(applyNow='true',expectedHlsSession=state['session'],timeMs=10000)
                    row['selectionReply']=api('streamSettings',selected)
                    state=replacement(2,state['session'],10000)
                    row['second']=dict(audio_count(state),effective=state['active']['effective'],pictures=advancing(state))
                    previous=state['session']
                    assert mcp('media.seek',context=identity,target_ms=120000).get('ok')
                    state=replacement(2,previous,120000)
                    row['seek']=dict(audio_count(state),effective=state['active']['effective'],pictures=advancing(state))
                    api('quality',dict(expectedHlsSession=state['session'],timeMs=123000,videoKbps=400 if args.qsv_budget else 1000,height=0))
                    state=replacement(2,state['session'],123000)
                    row['quality']={'effective':state['active']['effective']};row['quality'].update(audio_count(state));row['quality']['pictures']=advancing(state)
                    print(json.dumps({'engine':engine,'mode':mode,'passed':True}),flush=True)
                finally:
                    retire();browser_call(context.close);browser_call(browser.close);page=None
    report['passed']=True
except Exception as error:
    report['failure']={'type':type(error).__name__,'message':str(error)};raise
finally:
    try:
        observe_final_state(report,lambda:C.activity(cfg),lambda:C.request(cfg,'/SageTVWebPlayer/socket/capabilities'))
        target=out/('installed-audio-'+time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'.json');target.write_text(json.dumps(report,indent=2))
        print(json.dumps({'passed':report['passed'],'file':str(target)}),flush=True)
    finally:
        if controlWorker:controlWorker.shutdown(wait=True)
        if controlPool:controlPool.close()
if not report['passed']:raise SystemExit('Audio gate or independent cleanup failed')
