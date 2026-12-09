'use strict';
const assert=require('node:assert/strict');
const C=require('../src/main/webapp/js/miniclient-core.js');
const rate=new C.BufferFillRate();
assert.equal(rate.sample('a',0,0,10,false,1),null);
assert.equal(rate.sample('a',2000,2,13,false,1),1.5);
assert.equal(rate.sample('a',4000,4,11,false,1),-1);
assert.equal(rate.sample('a',6000,6,11,false,1),0);
assert.equal(rate.sample('a',6500,6.5,11,false,1),0);
assert.equal(rate.sample('b',8000,0,10,false,1),null);
assert.equal(rate.sample('b',10000,2,8,true,1),null);
assert.equal(rate.sample(null,12000,4,8,false,1),null);
assert.equal(rate.sample('b',14000,4,8,false,1),null);
assert.equal(rate.sample('b',22000,12,8,false,1),null); // suspended tab
assert.equal(rate.sample('b',24000,100,8,false,1),null); // forward seek
assert.equal(rate.sample('b',26000,1,8,false,1),null); // backwards
assert.equal(rate.sample('b',25000,2,8,false,1),null); // clock
assert.equal(rate.sample('b',27000,NaN,8,false,1),null);
assert.equal(C.compactPair(9.9,50,'time'),' 9.9/50.0s');
assert.equal(C.compactPair(120,180,'time'),' 2.0/ 3.0m');
assert.equal(C.compactPair(3750,4000,'bitrate'),'3750/4000kbps');
assert.equal(C.compactPair(10000,12000,'bitrate'),'10.0/12.0Mbps');
assert.equal(C.compactPair(9.9,NaN,'time'),' 9.9/   —s');
const snap={id:'owned',firstFrameMs:1,ahead:9.9,bufferTargetSeconds:20,configuredBufferSeconds:180,
 statusAgeMs:0,localTimeSeconds:10,status:{hlsSeconds:30,streamSettings:{effective:{videoTargetKbps:4000}}}};
let rows=C.diagnosticGaugeRows(snap,{maximum:4000,minimum:1000});
assert.deepEqual(rows.map(r=>r.name),['Health','Bitrate','Server']);
assert.equal(rows[0].text,' 9.9/20.0s');
assert.equal(rows[1].text,'4000/4000kbps');
rows=C.diagnosticGaugeRows({...snap,bufferTargetSeconds:0},{maximum:4000});
assert(Number.isNaN(rows[0].max));assert.equal(rows[0].text,' 9.9/   —s');
rows=C.diagnosticGaugeRows({...snap,statusAgeMs:11000},{maximum:4000});
assert(Number.isNaN(rows[2].value));
rows=C.diagnosticGaugeRows({...snap,id:''},{maximum:4000});assert.equal(rows.length,2);
rows=C.diagnosticGaugeRows({...snap,status:{streamSettings:{effective:{videoTargetKbps:0}}}},{maximum:4000});assert.equal(rows.length,2);
rows=C.diagnosticGaugeRows(snap,{maximum:4000,runtime:{available:true,appliedKbps:3000}});assert.equal(rows[1].text,'3000/4000kbps');
console.log('PASS compact stats: fill/drain/steady/discontinuities, fixed units, native unknown, stale reserve, copy/idle and applied target');
const network=new C.NetworkRate(),bytes=n=>({kind:'bytes',bytes:n,method:'payload'});
assert.equal(network.sample('a',0,bytes(900000)),null); // Never count pre-overlay history.
assert.deepEqual(network.sample('a',1000,bytes(1025000)),{act:1000,avg:1000,peak:1000,method:'payload',windowMs:1000});
assert.equal(network.sample('a',2000,bytes(1025000)).act,0); // HLS idle interval is real zero.
assert.equal(network.last.avg,500);
assert.equal(network.sample('a',3000,bytes(1275000)).peak,2000);
for(let t=4000;t<=12000;t+=1000)network.sample('a',t,bytes(1275000));
assert.equal(network.last.avg,200);assert.equal(network.last.windowMs,10000);assert.equal(network.last.peak,2000);
assert.equal(network.sample(null,13000,bytes(1275000)),null);
assert.equal(network.sample('a',14000,bytes(1275000)),null);assert.equal(network.peak,0);
assert.equal(network.sample('a',15000,bytes(100)),null); // Counter reset.
assert.equal(network.sample('a',22000,bytes(200)),null); // Suspension.
assert.equal(network.sample('a',23000,bytes(200),true),null); // Seek.
assert.equal(network.sample('b',24000,{kind:'unavailable'}),null);
const library={kind:'rate',kbps:819.2,method:'library recent'};
assert.equal(network.sample('b',25000,library),null);
assert.equal(network.sample('b',26000,library).act,819.2);
assert.equal(network.sample('b',27000,{kind:'unavailable'}).act,null);
assert.equal(network.last.peak,819.2); // Unknown interval is not zero, nor a new visible session.
assert.equal(network.sample('b',28000,library),null);
assert.equal(network.sample('b',29000,{...library,kbps:100}).peak,819.2);
assert.equal(C.networkRateText({act:9.9,avg:99.9,peak:10000}),'ACT: 9.9k • AVG:99.9k • PEAK:10.0M');
assert.equal(C.networkRateText(null).length,C.networkRateText({act:9.9,avg:99.9,peak:10000}).length);
console.log('PASS recent Network ACT/AVG/PEAK, weighted10s, visibility/source/seek/counter/suspension resets and anchored units');
