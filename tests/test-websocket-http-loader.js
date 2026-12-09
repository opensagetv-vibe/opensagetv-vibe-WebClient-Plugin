'use strict';
const assert=require('node:assert/strict'),S=require('../src/main/webapp/js/miniclient-streaming.js');
const flush=async()=>{for(let i=0;i<25;i++)await Promise.resolve();};
class Base{constructor(){}destroy(){}}
class Abort{constructor(){this.signal={aborted:false};}abort(){this.signal.aborted=true;}}
const source={url:'http://fixture/app/socket/'+'a'.repeat(32)+'/stream.ts'};
function fixture(overrides={}){
 const f={sockets:[],requests:[],arrivals:[],complete:[],errors:[],notices:[]};
 class Socket{constructor(url,protocol){Object.assign(this,{url,protocol,readyState:1});f.sockets.push(this);}close(){this.closed=true;}send(){}}
 const response=(from,chunks=[new Uint8Array([1,2,3,4])])=>({status:200,headers:{get:()=>String(from)},body:{getReader:()=>({read:async()=>chunks.length?{value:chunks.shift(),done:false}:{done:true},releaseLock(){}})}});
 const Fetch=async(url,options)=>{f.requests.push({url,options});return response(new URL(url).searchParams.get('bstart'));};
 const Loader=S.webSocketLoader({BaseLoader:Base},Socket,{allowHttpFallback:true,connectionTimeoutMs:2000,AbortController:Abort,fetch:Fetch,onHttpFallback:(...x)=>f.notices.push(x),...overrides});
 f.loader=new Loader();f.loader._onDataArrival=(data,from,received)=>f.arrivals.push({bytes:[...new Uint8Array(data)],from,received});
 f.loader._onComplete=(...x)=>f.complete.push(x);f.loader._onError=(_type,info)=>f.errors.push(info);f.response=response;return f;
}
(async()=>{
 let count=0;async function test(name,fn){await fn();console.log('PASS '+name);count++;}
 await test('one zero-byte timeout retry fences late socket callbacks and keeps exact offset',async()=>{
  const original=global.setTimeout;const timers=[],delays=[];
  try{
   global.setTimeout=(callback,delay)=>{timers.push(callback);delays.push(delay);return timers.length;};
   const f=fixture({retryColdConnect:true});f.loader.open(source,{from:188});
   const old=f.sockets[0];timers[0]();assert(old.closed);assert.equal(f.sockets.length,2);assert.deepEqual(delays,[2000,4000]);
   old.onopen();old.onmessage({data:new ArrayBuffer(188)});old.onerror();old.onclose({code:1006});
   assert.equal(f.arrivals.length,0);assert.equal(f.requests.length,0);
   f.sockets[1].onopen();f.sockets[1].onmessage({data:new ArrayBuffer(188)});
   assert.equal(f.arrivals.length,1);assert.equal(f.arrivals[0].from,188);assert.equal(f.requests.length,0);f.loader.destroy();
  }finally{global.setTimeout=original;}
 });
 await test('second timeout uses existing HTTP fallback once; abort cannot resurrect a retry',async()=>{
  const original=global.setTimeout;const timers=[];
  try{
   global.setTimeout=callback=>{timers.push(callback);return timers.length;};
   const f=fixture({retryColdConnect:true});f.loader.open(source,{from:376});
   timers[0]();timers[1]();await flush();assert.equal(f.sockets.length,2);assert.equal(f.requests.length,1);
   assert.equal(f.arrivals[0].from,376);f.loader.destroy();
   const stopped=fixture({retryColdConnect:true});stopped.loader.open(source,{from:0});const pending=timers.at(-1);
   stopped.loader.abort();pending();assert.equal(stopped.sockets.length,1);assert.equal(stopped.requests.length,0);stopped.loader.destroy();
  }finally{global.setTimeout=original;}
 });
 await test('strict delivery retries one cold connection without authorizing HTTP fallback',async()=>{
  const original=global.setTimeout;const timers=[],delays=[];
  try{
   global.setTimeout=(callback,delay)=>{timers.push(callback);delays.push(delay);return timers.length;};
   const f=fixture({allowHttpFallback:false,retryColdConnect:true,connectionTimeoutMs:8000});f.loader.open(source,{from:564});
   const old=f.sockets[0];timers[0]();assert(old.closed);assert.equal(f.sockets.length,2);assert.deepEqual(delays,[8000,8000]);
   old.onopen();old.onmessage({data:new ArrayBuffer(188)});assert.equal(f.arrivals.length,0);
   timers[1]();await flush();assert.equal(f.requests.length,0);assert.equal(f.errors.length,1);assert.equal(f.sockets.length,2);f.loader.destroy();
  }finally{global.setTimeout=original;}
 });
 await test('cold socket failure uses exact authenticated HTTP bytes and subsequent lazy refills avoid new sockets',async()=>{
  const f=fixture();f.loader.open(source,{from:1000});const old=f.sockets[0];old.onerror();await flush();
  assert.equal(f.requests.length,1);assert(f.requests[0].url.includes('/continuous/'+'a'.repeat(32)+'/stream.ts?bstart=1000'));
  assert.equal(f.requests[0].options.credentials,'same-origin');assert.equal(f.requests[0].options.cache,'no-store');assert(old.closed);
  assert.deepEqual(f.arrivals,[{bytes:[1,2,3,4],from:1000,received:4}]);assert.deepEqual(f.complete,[[1000,1003]]);
  f.loader.open(source,{from:1004});await flush();assert.equal(f.sockets.length,1);assert.equal(f.requests.length,2);
  assert.equal(f.arrivals[1].from,1004);assert.equal(f.notices.length,1);assert.equal(f.errors.length,0);f.loader.destroy();
 });
 await test('strict, protocol refusal and already-consumed socket data never switch delivery',async()=>{
  for(const kind of ['strict','protocol','consumed']){
   const f=fixture(kind==='strict'?{allowHttpFallback:false}:{});f.loader.open(source,{from:0});const ws=f.sockets[0];
   if(kind==='protocol'){ws.protocol='invalid';ws.onopen();}
   else if(kind==='consumed'){ws.onopen();ws.onmessage({data:new ArrayBuffer(188)});ws.onerror();}
   else ws.onerror();await flush();assert.equal(f.requests.length,0,kind);assert.equal(f.errors.length,1,kind);f.loader.destroy();
  }
 });
 await test('Abort cancels HTTP and rejects late headers/data and old socket callbacks',async()=>{
  let finish,request;const f=fixture({fetch:(url,options)=>{request={url,options};return new Promise(resolve=>finish=resolve);}});
  f.loader.open(source,{from:0});const ws=f.sockets[0];ws.onerror();f.loader.abort();assert(request.options.signal.aborted);
  finish(f.response(0));await flush();ws.onmessage({data:new ArrayBuffer(188)});assert.equal(f.arrivals.length,0);assert.equal(f.errors.length,0);f.loader.destroy();
 });
 await test('wrong HTTP byte witness, non-200 and oversized chunks fail without replay',async()=>{
  for(const kind of ['offset','status','size']){
   let calls=0;const f=fixture({fetch:async()=>{calls++;const result=f.response(kind==='offset'?1:0,kind==='size'?[new Uint8Array(1048577)]:undefined);if(kind==='status')result.status=206;return result;}});
   f.loader.open(source,{from:0});f.sockets[0].onerror();await flush();assert.equal(calls,1);assert.equal(f.arrivals.length,0);assert.equal(f.errors.length,1);f.loader.destroy();
  }
 });
 await test('HTTP consumer failure is surfaced, never retried or followed by another socket',async()=>{
  const f=fixture();f.loader._onDataArrival=()=>{throw Error('consumer');};f.loader.open(source,{from:0});f.sockets[0].onerror();await flush();
  assert.equal(f.errors.length,1);assert.equal(f.requests.length,1);assert.equal(f.sockets.length,1);assert.equal(f.complete.length,0);f.loader.destroy();
 });
 console.log('Same-producer HTTP byte recovery: '+count+' tests PASS');
})().catch(error=>{console.error(error);process.exitCode=1;});
