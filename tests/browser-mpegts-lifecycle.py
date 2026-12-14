"""WEB-161 external pinned-vendor teardown experiment; no SageTV connection.

Uses real MPEG-TS demux/MSE orchestration, not a mock library or physical GPU.
The immediate-destroy row is an expected negative control, never a playback PASS.
"""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
VENDOR_SHA256 = '72ac2e074f9e7cc2ce5d473ecd2d6caab5fb72791a2fd5fd3d2b086727f88d0d'

parser = argparse.ArgumentParser()
parser.add_argument('--vendor', required=True, help='Reviewed file, - for raw stdin, or base64:stdin for Windows-safe piping')
parser.add_argument('--engines', default='chromium,webkit')
parser.add_argument('--output', required=True)
args = parser.parse_args()
engines = args.engines.split(',')
assert engines and all(v in ('chromium', 'webkit') for v in engines)
target = Path(args.output).resolve()
assert target.parent == ((ROOT.parent.parent / 'workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-161')).resolve()
assert not target.exists(), 'Do not overwrite an existing experiment receipt'
if args.vendor == 'base64:stdin':
    vendor = base64.b64decode(sys.stdin.buffer.read(3 * 1024 * 1024 + 1).strip(), validate=True)
else:
    vendor = sys.stdin.buffer.read(2 * 1024 * 1024 + 1) if args.vendor == '-' else Path(args.vendor).read_bytes()
assert hashlib.sha256(vendor).hexdigest() == VENDOR_SHA256, 'Pinned vendor bytes changed'
fixture = (ROOT / 'tests/parity/fixtures/av-h264-aac.ts').read_bytes()
assert len(fixture) < 2 * 1024 * 1024
report = {'task': 'WEB-161', 'physicalPhone': False, 'serverUsed': False,
          'observedUtc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
          'vendorSha256': VENDOR_SHA256, 'fixtureSha256': hashlib.sha256(fixture).hexdigest(),
          'rows': [], 'passed': False}
try:
    with sync_playwright() as pw:
        for engine in engines:
            options = {'headless': True}
            if engine == 'chromium':
                options.update(executable_path=os.getenv('CHROMIUM_PATH', '/usr/local/bin/vibe-chromium'), args=['--no-sandbox'])
            browser = getattr(pw, engine).launch(**options)
            try:
                for mode in ('immediate', 'drain', 'raw-play', 'production-stop', 'production-replace'):
                    page = browser.new_page()
                    row = {'engine': engine, 'mode': mode, 'pageErrors': []}
                    report['rows'].append(row)
                    page.on('pageerror', lambda error, row=row: row['pageErrors'].append(
                        {'message': str(error)[:1000], 'stack': (error.stack or '')[:2500]}))
                    # Give real MSE a normal page origin. WebKit rejects a
                    # blob:null media source on the otherwise handy about:blank.
                    page.route('https://lifecycle.fixture/**', lambda route: route.fulfill(
                        status=200, content_type='text/html', body='<video id="video" muted playsinline></video>'))
                    page.goto('https://lifecycle.fixture/', wait_until='domcontentloaded')
                    page.add_script_tag(content=vendor.decode('utf-8'))
                    for name in ('miniclient-core.js', 'miniclient-streaming.js', 'miniclient-playback.js'):
                        page.add_script_tag(content=(ROOT / 'src/main/webapp/js' / name).read_text())
                    page.evaluate('''async mode => {
                        window.observed = {mediaInfo:0, statistics:0, destroyed:false,owners:0,destroys:0};
                        class FixtureLoader extends mpegts.BaseLoader {
                            constructor(){super('lifecycle-fixture');this._needStash=false;}
                            static isSupported(){return true;}
                            open(){window.fixtureLoader=this;this._status=2;}
                            abort(){this._status=4;}
                            destroy(){this.abort();super.destroy();}
                            feed(data){this._onDataArrival(data,0,data.byteLength);}
                        }
                        const library=Object.assign({},mpegts,{createPlayer:(source,config)=>{
                            observed.owners++;
                            const p=mpegts.createPlayer(source,Object.assign({},config,
                                {enableWorker:false,enableWorkerForMSE:false,enableStashBuffer:false,
                                 deferLoadAfterSourceOpen:false,customLoader:FixtureLoader}));
                            p.on(mpegts.Events.MEDIA_INFO,()=>observed.mediaInfo++);
                            p.on(mpegts.Events.STATISTICS_INFO,()=>observed.statistics++);
                            const destroy=p.destroy.bind(p);p.destroy=()=>{destroy();observed.destroys++;observed.destroyed=true;};
                            return p;
                        }});
                        if(mode.startsWith('production-')){
                            window.playback=new SageMiniPlayback({video,settings:()=>({maxBufferSeconds:30}),
                                status:async id=>({session:id,running:true,hlsSeconds:8}),
                                loadMpegts:async()=>library,resolveUrl:u=>u,error:()=>{},message:()=>{}});
                            window.startEvent=id=>({hlsSession:id,transport:'mpegts',durationMs:8000,
                                streamUrl:'http://fixture.invalid/'+id+'.ts'});
                            await playback.start(startEvent('old'));
                        }else{
                            const p=window.fixturePlayer=library.createPlayer(
                                {type:'mpegts',isLive:false,url:'http://fixture.invalid/owned.ts'},{});
                            p.attachMediaElement(video);p.load();
                        }
                    }''', mode)
                    page.wait_for_function('!!window.fixtureLoader', timeout=10000)
                    page.evaluate('''({data,mode})=>{
                        const raw=atob(data),bytes=Uint8Array.from(raw,c=>c.charCodeAt(0));
                        fixtureLoader.feed(bytes.buffer);
                        const destroy=()=>fixturePlayer.destroy();
                        if(mode.startsWith('production-')){
                            if(mode==='production-replace'){
                                window.replacement=playback.start(startEvent('new')).then(()=>{
                                    observed.replacementId=playback.id;observed.replacementSrc=video.src;
                                });
                            }else{
                                playback.stop();observed.pausedImmediately=video.paused;
                                observed.ownerClearedImmediately=playback.tsPlayer===null;
                            }
                        }else if(mode==='raw-play'){
                            video.muted=true;video.play().then(()=>observed.playResult='resolved',e=>observed.playResult=String(e));
                        }else if(mode==='immediate')destroy();else Promise.resolve().then(destroy);
                    }''', {'data': base64.b64encode(fixture).decode('ascii'), 'mode': mode})
                    page.wait_for_timeout(250)
                    if mode == 'production-replace':
                        page.evaluate('''data=>{
                            const raw=atob(data);fixtureLoader.feed(Uint8Array.from(raw,c=>c.charCodeAt(0)).buffer);
                            video.muted=true;video.play().then(()=>observed.playResult='resolved',e=>observed.playResult=String(e));
                        }''', base64.b64encode(fixture).decode('ascii'))
                    if mode in ('production-replace', 'raw-play'):
                        try:
                            page.wait_for_function('video.videoWidth>0&&video.readyState>=2&&video.currentTime>0.1', timeout=10000)
                        except Exception as error:
                            row['presentationFailure'] = type(error).__name__
                        row['presentation'] = page.evaluate('''()=>({width:video.videoWidth,height:video.videoHeight,
                            readyState:video.readyState,networkState:video.networkState,paused:video.paused,
                            error:video.error?{code:video.error.code,message:video.error.message}:null,
                            buffered:Array.from({length:video.buffered.length},(_,i)=>[video.buffered.start(i),video.buffered.end(i)]),
                            time:video.currentTime,decodedFrames:video.getVideoPlaybackQuality?.().totalVideoFrames??video.webkitDecodedFrameCount??null})''')
                    row['observed'] = page.evaluate('observed')
                    if mode == 'production-replace':
                        row['replacementStable'] = page.evaluate("playback.id==='new'&&!!playback.tsPlayer&&video.src===observed.replacementSrc&&!!video.src")
                    row['nullEmitterObserved'] = any('_emitter' in v['message'] or
                        "null (reading 'emit')" in v['message'] for v in row['pageErrors'])
                    print(json.dumps(row), flush=True)
                    if mode == 'production-replace':
                        page.evaluate('playback.stop()')
                        page.wait_for_timeout(20)
                    elif mode == 'raw-play':
                        page.evaluate('fixturePlayer.destroy()')
                    page.close()
            finally:
                browser.close()
    report['passed'] = all(
        (row['observed']['destroyed'] if row['mode']!='raw-play' else True) and
        not row.get('presentationFailure') and
        (row['nullEmitterObserved'] if row['mode'] == 'immediate' else not row['pageErrors']) and
        (row['observed'].get('pausedImmediately') and row['observed'].get('ownerClearedImmediately')
         if row['mode'] == 'production-stop' else True) and
        (row.get('replacementStable') and row['observed']['owners']==2 and row['observed']['destroys']==1
         if row['mode'] == 'production-replace' else True)
        for row in report['rows'])
finally:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('REPORT', target)
if not report['passed']:
    raise SystemExit('Pinned-vendor negative/control comparison did not meet its expected result')
