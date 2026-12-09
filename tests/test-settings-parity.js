'use strict';
const assert=require('node:assert/strict');
const Core=require('../src/main/webapp/js/miniclient-core.js');
const Stream=require('../src/main/webapp/js/miniclient-streaming.js');
assert.equal(Stream.DEFAULTS.player,'mpegts');
assert.equal(Stream.normalize({}).player,'mpegts');
assert.equal(Stream.toParams({}).stream_player,'mpegts');
for(const player of ['auto','hls','native','mpegts','websocket']){
 assert.equal(Stream.normalize({player}).player,player,'upgrade must preserve saved player');
}
assert.equal(Stream.normalize({adaptiveQuality:true}).player,'hls','adjusted bitrate retains qualified HLS route');
assert.equal(Stream.normalize({player:'native',adaptiveQuality:true}).player,'native');
assert.equal(Stream.normalize({allowFallback:false}).allowFallback,false);
assert.equal(Stream.normalize({companionDvd:true}).companionDvdTransform,false);
assert.equal(Stream.normalize({companionDvd:true,companionDvdTransform:true}).companionDvdTransform,true);
assert.equal(Stream.toParams(Stream.normalize({companionDvdTransform:true})).stream_companionDvdTransform,true);
assert.equal(Core.normalizeSettings({showStats:true}).showStatsInfo,true);
assert.equal(Core.normalizeSettings({}).showStatsInfo,false);
assert.equal(Core.normalizeSettings({showStats:false,showStatsInfo:true}).showStatsInfo,true);
assert.equal(Core.normalizeSettings({showStats:true,showStatsInfo:false}).showStatsInfo,false);
for(const target of [30,60,90,180,300,600]){
 const cfg=Stream.mpegtsConfig(target);
 assert.equal(cfg.lazyLoadMaxDuration,target);
 assert(cfg.lazyLoadRecoverDuration>=target*.8);
 assert(cfg.lazyLoadRecoverDuration>=target-15);
 assert(cfg.lazyLoadRecoverDuration<target);
 assert.equal(cfg.liveSync,false);
}
console.log('PASS legacy stats migration, independent modes and bounded near-full TS refill');
