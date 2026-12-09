'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const Streaming=require('../src/main/webapp/js/miniclient-streaming.js');
const Playback=require('../src/main/webapp/js/miniclient-playback.js');
const Clock=require('./test-miniclient-core.js');
const flush=async()=>{for(let i=0;i<15;i++)await Promise.resolve();};
function fixture(){
 const f={clock:new Clock(),instances:[],fallbacks:[],recoveries:[],messages:[],errors:[],cfg:{maxBufferSeconds:180},st:{transport:'mpegts',running:true,hlsSeconds:200,playlistReady:true,segments:0,endList:false}};
 f.video={currentTime:0,volume:1,paused:true,ended:false,videoWidth:1280,videoHeight:720,ranges:[],
  get buffered(){const a=this.ranges;return {length:a.length,start:i=>a[i][0],end:i=>a[i][1]};},
  play(){this.paused=false;return Promise.resolve();},pause(){this.paused=true;},load(){this.currentTime=0;},removeAttribute(){},canPlayType(){return '';}};
 f.lib={version:'1.8.0-mock',getFeatureList:()=>({mseLivePlayback:true}),Events:{ERROR:'error',STATISTICS_INFO:'stats',MEDIA_INFO:'media'},createPlayer:(source,config)=>{
  const p={source,config,handlers:{},loads:0,destroyed:false,on(e,h){this.handlers[e]=h;},attachMediaElement(v){this.video=v;},load(){this.loads++;},destroy(){this.destroyed=true;}};
  f.instances.push(p);return p;
 }};
 f.player=new Playback({video:f.video,clock:f.clock,settings:()=>f.cfg,status:async id=>({...f.st,session:id}),loadMpegts:async()=>f.lib,loadHls:async()=>null,resolveUrl:s=>s,
   fallback:async q=>{f.fallbacks.push(q);return {ok:true};},recover:async q=>{f.recoveries.push(q);return {ok:true};},message:m=>f.messages.push(m),error:m=>f.errors.push(m)});
 f.start=(id='ts',extra={})=>f.player.start({hlsSession:id,transport:'mpegts',streamUrl:'continuous/'+id+'/stream.ts',durationMs:600000,streamSettings:{requested:Streaming.DEFAULTS},...extra});
 return f;
}
(async()=>{
 let count=0;async function test(name,fn){await fn();console.log('PASS '+name);count++;}
 await test('explicit WebSocket keeps byte-resume loader on main IO and reports actual delivery',async()=>{
  const f=fixture();f.lib.BaseLoader=class{};f.player.o.WebSocket=class{};
  await f.start('ws',{streamUrl:'socket/'+'a'.repeat(32)+'/stream.ts',streamSettings:{requested:{...Streaming.DEFAULTS,player:'websocket'}}});
  assert.equal(f.fallbacks.length,0);assert.equal(typeof f.instances[0].config.customLoader,'function');
  assert.equal(f.instances[0].config.enableWorker,false);assert.equal(f.player.snapshot().delivery,'websocket');assert.equal(f.player.snapshot().workerRequested,false);f.player.stop();
 });
 await test('unavailable WebSocket loader uses the existing single owned HLS fallback',async()=>{
  const f=fixture();await f.start('ws',{streamSettings:{requested:{...Streaming.DEFAULTS,player:'websocket'}}});
  assert.equal(f.fallbacks.length,1);assert.equal(f.instances.length,0);f.player.stop();
 });
 await test('same-producer HTTP loader status preserves decoder/pause/offset/quality and reports actual worker policy',async()=>{
  const f=fixture(),id='a'.repeat(32);f.lib.BaseLoader=class{};f.player.o.WebSocket=class{};
  const real=Streaming.webSocketLoader;let options;
  Streaming.webSocketLoader=(lib,socket,opts)=>{options=opts;return real(lib,socket,opts);};
  try{
   await f.start(id,{streamUrl:'socket/'+id+'/stream.ts',startSeconds:120,paused:true,streamSettings:{requested:{...Streaming.DEFAULTS,player:'websocket',videoKbps:2000}}});
   f.player.control('pause');const original=f.instances[0],serial=f.player.generation;
   assert(options.allowHttpFallback);assert.equal(options.connectionTimeoutMs,2000);options.onHttpFallback('connect-timeout',5000);
   assert.equal(f.instances.length,1);assert(!original.destroyed);assert.equal(f.player.id,id);assert.equal(f.player.generation,serial);
   assert.equal(f.player.startSeconds,120);assert(f.player.intentPaused);assert(f.video.paused);
   assert.equal(f.player.streamSettings.requested.videoKbps,2000);assert.equal(f.player.streamSettings.requested.player,'websocket');
   assert.equal(f.player.snapshot().delivery,'mpegts');assert.equal(f.player.snapshot().workerRequested,false);
   assert.equal(f.fallbacks.length,0);assert.equal(f.recoveries.length,0);
   const oldCallback=options.onHttpFallback;await f.start('new');oldCallback('late',0);
   assert.equal(f.player.snapshot().socketHttpFallbackAttempted,false);assert.equal(f.player.snapshot().workerRequested,true);f.player.stop();
  }finally{Streaming.webSocketLoader=real;}
 });
 await test('web settings match validated server ranges, migrate schema 1, and preserve literal CEA choices',()=>{const legacy={videoKbps:4000,audioKbps:128,encoder:'qsv',audioLanguage:'es',captions:'708',captionService:2,audioTrack:4};const normalized=Streaming.normalize(legacy);assert.equal(normalized.profileSchemaVersion,8);assert.equal(normalized.captionAuthority,'off');assert.equal(normalized.captions,'708');assert.equal(normalized.captionService,2);const p=Streaming.toParams(normalized);assert.equal(p.stream_videoKbps,4000);assert.equal(p.stream_audioKbps,128);assert.equal(p.stream_encoder,'qsv');assert.equal(p.stream_captionService,2);assert.equal(p.stream_subtitleTrack,-1);assert.equal(p.stream_subtitleMode,'off');assert.equal(p.stream_subtitleForcedOnly,false);assert.throws(()=>Streaming.normalize({videoKbps:'1;bad'}));assert.throws(()=>Streaming.normalize({captions:'608',captionService:5}));const tele=Streaming.normalize({captions:'teletext',captionPage:888,captionLanguage:'eng'});assert.equal(tele.captionPage,888);assert.equal(tele.captionLanguage,'eng');});
 await test('MPEG-TS startup is independent of large reserve and never uses HLS segment gate',async()=>{const f=fixture();f.st.segments=0;await f.start();await flush();assert.equal(f.instances.length,1);assert.equal(f.instances[0].config.enableStashBuffer,false);assert.equal(f.instances[0].config.lazyLoadMaxDuration,180);assert.equal(f.instances[0].source.isLive,false);assert.equal(f.player.snapshot().transport,'mpegts');assert(f.player.attached);f.player.stop();});
 await test('DVR lazy loading is enabled instead of live-edge chasing with unbounded download',()=>{const c=Streaming.mpegtsConfig(300);assert.equal(c.isLive,false);assert(c.lazyLoad);assert.equal(c.lazyLoadMaxDuration,300);assert.equal(c.lazyLoadRecoverDuration,285);assert.equal(c.liveBufferLatencyChasing,false);assert.equal(c.liveSync,false);assert.equal(c.seekType,'param');assert.equal(c.seekParamStart,'bstart');});
 await test('MPEG-TS keeps worker transmuxing but MSE lifetime is synchronous during replacement',()=>{const c=Streaming.mpegtsConfig(180);assert.equal(c.enableWorker,true);assert.equal(c.enableWorkerForMSE,false,'worker MSE destroy has no public completion handshake and races replacement');assert(c.autoCleanupSourceBuffer);assert.equal(c.autoCleanupMaxBackwardDuration,60);});
 await test('progress/repeated status does not restart a healthy TS loader',async()=>{const f=fixture();await f.start();for(let i=0;i<20;i++){f.video.currentTime=i;f.video.ranges=[[0,180+i]];await f.player.hlsHealth();}assert.equal(f.instances[0].loads,1);assert.equal(f.fallbacks.length,0);assert.equal(f.recoveries.length,0);f.player.stop();});
 await test('pause keeps TS loader alive and never turns buffer refill into Play',async()=>{const f=fixture();await f.start();await flush();f.player.control('pause');f.video.ranges=[[0,180]];await f.player.hlsHealth();assert(f.video.paused);assert.equal(f.instances[0].loads,1);assert(!f.instances[0].destroyed);f.player.stop();});
 await test('TS error requests one guarded fallback at absolute recording position',async()=>{const f=fixture();await f.start('a',{startSeconds:120});f.video.currentTime=7;f.instances[0].handlers.error('media','unsupported');await flush();f.instances[0].handlers.error('network','again');await flush();assert.deepEqual(f.fallbacks,[{timeMs:127000,expectedHlsSession:'a'}]);f.player.stop();});
 await test('strict no-fallback policy stops with useful error instead of changing codec',async()=>{const f=fixture();await f.start('a',{streamSettings:{requested:{allowFallback:'false'}}});await f.player.fallbackTs('unsupported');assert.equal(f.fallbacks.length,0);assert(f.player.intentPaused);assert(f.messages.some(m=>m.includes('disabled')));f.player.stop();});
 await test('old asynchronous mpegts vendor load cannot attach over a replacement stream',async()=>{const f=fixture();let resolve;f.player.o.loadMpegts=()=>new Promise(r=>resolve=r);const old=f.start('old');await flush();f.player.o.loadMpegts=async()=>f.lib;await f.start('new');resolve(f.lib);await old;assert.equal(f.instances.length,1);assert(f.instances[0].source.url.includes('new'));f.player.stop();});
 await test('TS seek tears down old MSE owner and preserves paused state',async()=>{const f=fixture();await f.start('a');f.player.control('pause');await f.start('b',{seek:true,startSeconds:50});assert(f.instances[0].destroyed);assert(f.player.intentPaused);assert.equal(f.player.absoluteTime(),50000);f.player.stop();});
 await test('Stop pauses immediately but drains queued vendor callbacks before destroying the old owner',async()=>{
  const f=fixture();await f.start('old');const old=f.instances[0];let callbackFinished=false;
  const queued=Promise.resolve().then(()=>{assert(!old.destroyed);callbackFinished=true;old.handlers.media({});old.handlers.error('network','retired');});
  f.player.stop();assert(f.video.paused);assert.equal(f.player.tsPlayer,null);assert(!old.destroyed);
  await queued;await flush();assert(callbackFinished);assert(old.destroyed);assert.equal(f.player.tsRetirement,null);assert.equal(f.errors.length,0);assert.equal(f.fallbacks.length,0);
 });
 await test('replacement cannot attach until old destruction finishes and cannot be detached later',async()=>{
  const f=fixture();await f.start('old');const old=f.instances[0];let destroys=0;
  old.destroy=()=>{destroys++;old.destroyed=true;f.video.removeAttribute();};
  const original=f.lib.createPlayer;f.lib.createPlayer=(...args)=>{assert(old.destroyed);return original(...args);};
  const replacement=f.start('new');assert(f.video.paused);assert(!old.destroyed);
  await replacement;assert.equal(destroys,1);assert.equal(f.player.id,'new');assert.equal(f.instances.length,2);
  await flush();assert.equal(destroys,1);assert(!f.instances[1].destroyed);f.player.stop();await flush();
 });
 await test('overlapping replacement and Stop retire once and never attach a superseded source',async()=>{
  const f=fixture();await f.start('old');const old=f.instances[0];let destroys=0;
  old.destroy=()=>{old.destroyed=true;destroys++;};
  const first=f.start('superseded'),second=f.start('newest');await Promise.all([first,second]);
  assert.equal(destroys,1);assert.equal(f.instances.length,2);assert(f.instances[1].source.url.includes('newest'));
  f.player.stop();f.player.stop();await flush();assert(f.instances[1].destroyed);assert.equal(f.player.tsRetirement,null);
 });
 await test('TS to HLS and native replacement wait for teardown without changing the selected playback route',async()=>{
  for(const native of [false,true]){
   const f=fixture();await f.start('old');const old=f.instances[0];let attaches=0;
   f.st={playlistReady:true,segments:10,hlsSeconds:20,running:true,endList:false};
   class Hls{
    static isSupported(){return true;}static Events={ERROR:'error',MANIFEST_PARSED:'manifest'};
    constructor(config){this.config=config;}on(){}loadSource(){}
    attachMedia(){assert(old.destroyed);attaches++;}destroy(){}
   }
   f.player.o.loadHls=async()=>native?null:Hls;f.video.canPlayType=()=>native?'maybe':'';
   f.player.o.resolveUrl=u=>{assert(old.destroyed);return u;};
   await f.player.start({hlsSession:'replacement',transport:'hls',playlistUrl:'replacement.m3u8',
    durationMs:600000,streamSettings:{requested:{player:native?'native':'hls'}}});
   assert(old.destroyed);assert.equal(f.player.transport,'hls');assert(f.player.attached);
   assert.equal(attaches,native?0:1);assert.equal(f.player.tsRetirement,null);f.player.stop();
  }
 });
 await test('completed TS production with an unplayed reserve does not trigger recovery',async()=>{const f=fixture();await f.start();f.st.running=false;f.st.endList=true;f.st.hlsSeconds=600;f.video.currentTime=5;f.video.ranges=[[0,185]];await f.player.hlsHealth();assert.equal(f.recoveries.length,0);assert.equal(f.fallbacks.length,0);f.player.stop();});
 await test('unsupported MSE invokes compatibility fallback without claiming playback',async()=>{const f=fixture();f.lib.getFeatureList=()=>({mseLivePlayback:false});await f.start();assert.equal(f.instances.length,0);assert.equal(f.fallbacks.length,1);f.player.stop();});
 global.window=global;require('../src/main/webapp/js/atsc-captions.js');
 await test('CEA-608 side-channel triples reach the real decoder and render by media time',()=>{let text='';const d=new SageAtscCaptions({onCaption:t=>text=t});d.pushCcData(Uint8Array.from([252,148,32,252,72,73,252,148,47]),2000);d.updateTime(1000);assert.equal(text,'');d.updateTime(2050);assert.equal(text,'HI');});
 await test('CEA-708 side-channel service selection remains separate from CC1',()=>{let text='';const d=new SageAtscCaptions({service:'708-1',onCaption:t=>text=t});d.pushCcData(Uint8Array.from([255,2,34,254,79,75]),1000);d.updateTime(1050);assert.equal(text,'OK');});
 await test('bounded caption history retains cursor position during long playback',()=>{const d=new SageAtscCaptions();for(let i=0;i<5000;i++)d.addCue(1,i,'t'+i);d.updateTime(4800);const before=d.cueCursor;d.addCue(1,5000,'final');assert.equal(d.cueCursor,before-1000);assert(d.cues.length<=5000);});
 const actual='build/test-results/stream-caption-packets.json';
 if(fs.existsSync(actual))await test('real FFmpeg original-video sidecar renders HI using browser caption decoder',()=>{const data=JSON.parse(fs.readFileSync(actual,'utf8'));let text='';const d=new SageAtscCaptions({onCaption:t=>text=t});for(const [pts,hex]of data.packets)d.pushCcData(Uint8Array.from(Buffer.from(hex,'hex')),pts);d.updateTime(5000);assert.equal(text,'HI');assert(d.getStats().cea608Pairs>750);});
 const CaptionController=require('../src/main/webapp/js/miniclient-captions.js');
 await test('caption fetch responses from a stopped recording cannot paint the next video',async()=>{let resolve,rendered='';const c=new CaptionController({Decoder:SageAtscCaptions,timeMs:()=>5000,render:t=>rendered=t,fetch:()=>new Promise(r=>resolve=r)});c.start({hlsSession:'old',streamSettings:{requested:{captions:'608',captionService:1}}});c.stop();resolve({cursor:20,packets:[[0,'fc4849fc942f']]});await flush();assert.equal(rendered,'');assert.equal(c.queue.length,0);});
 console.log('MPEG-TS/settings/captions: '+count+' tests PASS (mpegts.js adapter mocked; codec/CC parser tests real)');
})().catch(e=>{console.error(e);process.exitCode=1;});
