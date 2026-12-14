"""WEB-121 bounded browser delivery outage on stock232, not a VPN/phone test.

Abort only the owned browser's HLS GETs. Never kill an encoder, stop a capture,
change a tuner, alter Core, or replay Watch/Seek after a timeout. Installed code
is hash checked; the only script addition is a passive snapshot accessor.
"""
import argparse, base64, hashlib, importlib.util, json, re, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--run-stock232',action='store_true')
p.add_argument('--engines',default='chromium,webkit');p.add_argument('--task',choices=('WEB-121','WEB-149'),default='WEB-121');args=p.parse_args()
if not args.run_stock232:raise SystemExit('Explicit stock232 opt-in required')
engines=args.engines.split(',')
assert engines and all(e in ('chromium','webkit') for e in engines)
spec=importlib.util.spec_from_file_location('commission',ROOT/'scripts/commission-mobile.py')
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C);cfg=C.configuration()
identity='da92a86446be';owned=None;page=None
out=(ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active')/args.task;out.mkdir(parents=True,exist_ok=True)
path=out/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-hls-outage.json')
assert not path.exists()
report={'passed':False,'physicalPhone':False,'fault':'owned-browser HLS GET aborts, not source or real VPN failure','rows':[]}
pool=ThreadPoolExecutor(max_workers=1)
revision=re.search(r'js/miniclient-playback\.js\?v=3\.3\.0-(web\d+\.\d+)',(ROOT/'src/main/webapp/miniclient.html').read_text()).group(1)
def call(endpoint,values=None,**kw):
    future=pool.submit(C.request,cfg,endpoint,values,**kw)
    while not future.done():
        if page is not None and not page.is_closed():page.wait_for_timeout(50)
        else:time.sleep(.05)
    return future.result()
def mcp(action,**values):return call('/v1/control',dict(action=action,**values),mcp=True)
def snap():return page.evaluate('__outageSnapshot()')
def retire():
    global owned
    if page is not None and not page.is_closed():page.close()
    if owned:
        token=owned;owned=None
        try:call('/SageTVWebPlayer/api/miniclient',dict(action='stop',session=token))
        except RuntimeError as error:
            if not str(error).startswith('HTTP 404:'):raise
    deadline=time.monotonic()+60
    while not call('/v1/control',dict(action='server.activity'),mcp=True).get('safeToRestart'):
        if time.monotonic()>deadline:raise RuntimeError('Owned teardown not independently idle')
        time.sleep(.5)
try:
    assert C.activity(cfg).get('safeToRestart'),'Preserve existing recordings/users'
    media=mcp('media.resolve_exact_path',path='/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts')
    assert media.get('mediaFileId'),'Canonical test fixture missing'
    with sync_playwright() as pw:
        for engine in engines:
            row={'engine':engine,'passed':False,'abortedRequests':0,'samples':[]};report['rows'].append(row)
            browser=getattr(pw,engine).launch(headless=True,**({'executable_path':'/usr/local/bin/vibe-chromium','args':['--no-sandbox']} if engine=='chromium' else {}))
            auth='Basic '+base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()
            ctx=browser.new_context(http_credentials={'username':cfg['web_username'],'password':cfg['web_password']},extra_http_headers={'Authorization':auth},service_workers='block')
            page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
            blocked=False
            def script(route):
                response=route.fetch();raw=response.body()
                assert hashlib.sha256(raw).digest()==hashlib.sha256((ROOT/'src/main/webapp/js/miniclient.js').read_bytes()).digest(),'Installed main differs'
                before,after=raw.decode().rsplit('})();',1)
                route.fulfill(response=response,body=before+'window.__outageSnapshot=()=>playback.snapshot();window.__outageOwner=()=>({session,clientId:stableClientId()});\n})();'+after)
            def delivery(route):
                if blocked and route.request.method=='GET':
                    row['abortedRequests']+=1;route.abort('connectionfailed')
                else:route.continue_()
            page.route('**/js/miniclient.js?*',script);page.route('**/hls/**',delivery)
            page.add_init_script("localStorage.setItem('sagetvWebMiniClientId','DA92A86446BE');localStorage.setItem('sagetvWebStreaming.v1',JSON.stringify({player:'hls',videoMode:'transcode',encoder:'auto',videoKbps:1000,resolution:'480',allowFallback:true}));localStorage.setItem('sagetvWebMiniClientSettings.v1',JSON.stringify({mute:true,maxBufferSeconds:6,adaptiveQuality:false}));")
            try:
                page.goto(cfg['web_base_url'].rstrip('/')+'/SageTVWebPlayer/miniclient.html',wait_until='domcontentloaded')
                page.wait_for_function("connectionStatus.textContent.toLowerCase().startsWith('connected')",timeout=45000)
                owner=page.evaluate('__outageOwner()')
                assert owner['session'] and owner['clientId'].lower()==identity,'Exact browser owner required'
                owned=owner['session']
                page.wait_for_timeout(1500)
                assert mcp('media.clear_watched',media_id=media['mediaFileId'],confirm='true').get('ok')
                assert mcp('media.watch',context=identity,media_id=media['mediaFileId'],wait_ms=0).get('ok')
                page.wait_for_function('videoPlane.videoWidth>0&&videoPlane.currentTime>1&&!videoPlane.paused',timeout=90000)
                before=snap();assert before['delivery']=='hls' and before['browserEngine']=='HLS / MSE'
                row['before']={k:before[k] for k in ('id','timeMs','ahead','recoveries','element')}
                blocked=True;began=time.monotonic()
                while time.monotonic()-began<25:
                    page.wait_for_timeout(1000);s=snap()
                    row['samples'].append({k:s[k] for k in ('id','timeMs','ahead','recoveries','rebuffering','intentPaused') if k in s})
                assert row['abortedRequests']>=2,'No actual delivery outage observed'
                assert any(s['ahead']<.25 and s['rebuffering'] for s in row['samples']),'Outage did not actually deplete playback'
                row['outageSeconds']=round(time.monotonic()-began,2);blocked=False;restored=time.monotonic()
                page.wait_for_function('()=>{const s=__outageSnapshot();return !s.rebuffering&&!s.element.paused&&s.element.videoWidth>0&&s.ahead>.5}',timeout=60000)
                first=snap();row['restoredSamples']=[{k:first[k] for k in ('timeMs','element')}]
                decoded=0;resets=0;last_frames=first['element']['quality']['totalVideoFrames']
                for _ in range(10):
                    page.wait_for_timeout(1000);after=snap();frames=after['element']['quality']['totalVideoFrames']
                    # A browser media pipeline may reset its quality counter.
                    # Count only witnessed positive deltas, never the reset.
                    if frames<last_frames:resets+=1
                    else:decoded+=frames-last_frames
                    last_frames=frames;row['restoredSamples'].append({k:after[k] for k in ('timeMs','element')})
                row['observedDecodedFrameDelta']=decoded;row['qualityCounterResets']=resets
                assert decoded>20,'Recovery acceptance is not decoded output'
                assert after['timeMs']>first['timeMs']+3000 and first['timeMs']>=before['timeMs'],'Wrong playback position or frozen clock'
                assert after['recoveries']<6 and not after['paused'],'Recovery exhausted its budget or overrode intent'
                row['after']={k:after[k] for k in ('id','timeMs','ahead','recoveries','element')}
                row['restoreToObservedProgressMs']=round((time.monotonic()-restored)*1000)
                state=call('/SageTVWebPlayer/api/hls?session='+after['id'])
                assert state['streamHealth']['browserRevision']==revision,'Loaded telemetry revision differs'
                row['loadedRevision']=revision;row['sameProducer']=after['id']==before['id']
                assert not errors,errors
                row['passed']=True
                print(json.dumps({k:row[k] for k in ('engine','passed','abortedRequests','sameProducer','restoreToObservedProgressMs')}),flush=True)
            except Exception as error:
                row['error']=str(error)[:600]
                try:row['failure']=snap()
                except Exception:pass
                raise
            finally:
                blocked=False;retire();ctx.close();browser.close()
    report['passed']=True
finally:
    if owned:retire()
    report['finalActivity']=C.activity(cfg)
    path.write_text(json.dumps(report,indent=2)+'\n')
    pool.shutdown(wait=True)
    print(json.dumps({'passed':report['passed'],'report':str(path)}),flush=True)
