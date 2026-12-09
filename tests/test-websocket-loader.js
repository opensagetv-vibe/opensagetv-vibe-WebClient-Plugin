'use strict';
const assert=require('node:assert/strict');
const S=require('../src/main/webapp/js/miniclient-streaming.js');
class Base{constructor(name){this.name=name;}destroy(){this.dead=true;}}
const sockets=[];
class Socket{constructor(url,protocol){this.url=url;this.protocol=protocol;this.readyState=1;this.sent=[];sockets.push(this);}send(s){this.sent.push(s);}close(){this.closed=true;}}
const Loader=S.webSocketLoader({BaseLoader:Base},Socket),loader=new Loader(),source={url:'http://server/app/socket/'+'a'.repeat(32)+'/stream.ts'};
let arrivals=[],complete=[],errors=[];
loader._onDataArrival=(...args)=>arrivals.push(args);loader._onComplete=(...args)=>complete.push(args);loader._onError=(...args)=>errors.push(args);
loader.open(source,{from:1000});let old=sockets.at(-1);old.onopen();assert.deepEqual(old.sent,['START 1000']);assert(old.url.startsWith('ws://'));
old.onmessage({data:new ArrayBuffer(188)});assert.equal(arrivals[0][1],1000);assert.equal(arrivals[0][2],188);assert.equal(old.sent.at(-1),'ACK 1188');
loader.abort();old.onmessage({data:new ArrayBuffer(188)});assert.equal(arrivals.length,1);old.onclose({code:1000});assert.equal(complete.length,0);
loader.open(source,{from:1188});let current=sockets.at(-1);current.onopen();current.onmessage({data:new ArrayBuffer(188)});assert.equal(arrivals.at(-1)[1],1188);
current.onclose({code:1000});assert.deepEqual(complete,[[1188,1375]]);
loader.open({...source,url:source.url.replace('http:','https:')},{from:0});current=sockets.at(-1);assert(current.url.startsWith('wss://'));current.onopen();current.onclose({code:1011});assert.equal(errors.length,1);
loader.open(source,{from:0});current=sockets.at(-1);current.onopen();current.onmessage({data:'not binary'});assert.equal(errors.length,2);assert(current.closed);
assert.throws(()=>loader.open(source,{from:-1}));assert.throws(()=>loader.open({url:'http://server/other'},{from:0}));
assert.throws(()=>loader.open(source,{from:NaN}));
loader.open(source,{from:0});current=sockets.at(-1);current.protocol='other';current.onopen();assert.equal(errors.length,3);
loader.destroy();assert.equal(loader.dead,true);
const connection=new Loader();let detail;connection._onError=(_,info)=>detail=info;
connection.open(source,{from:0});sockets.at(-1).onerror();assert.equal(detail.vibeSocketPhase,'connect-error');assert.equal(detail.receivedBytes,0);
connection.open(source,{from:0});current=sockets.at(-1);current.onopen();current.onmessage({data:'bad'});assert.equal(detail.vibeSocketPhase,'protocol-error');
connection.destroy();
const originalTimer=global.setTimeout;let budget;
try{
 global.setTimeout=(_callback,delay)=>{budget=delay;return 0;};
 const Fast=S.webSocketLoader({BaseLoader:Base},Socket,{connectionTimeoutMs:2000}),fast=new Fast();
 fast.open(source,{from:0});assert.equal(budget,2000);fast.destroy();
 const strict=new Loader();strict.open(source,{from:0});assert.equal(budget,8000);strict.destroy();
}finally{global.setTimeout=originalTimer;}
assert.equal(S.normalize({player:'websocket'}).player,'websocket');
console.log('PASS WebSocket loader byte resume, ws/wss, credit ACK, stale owner/abort/EOF/error, bounded binary and profile guards');
