package org.opensagetv.webplayer;

/** Real bridge/stock wire clocks with fake producers; not physical proof. */
public final class BufferedSeekSmoke {
 static void check(boolean ok,String why){MiniClientNativeSeekSmoke.check(ok,why);}
 static final class Fixture implements AutoCloseable {
  final MiniClientNativeSeekSmoke.Factory factory=new MiniClientNativeSeekSmoke.Factory();
  final MiniClientSession owner=MiniClientNativeSeekSmoke.owner(factory);
  final MiniClientMediaBridge bridge=MiniClientNativeSeekSmoke.seed(owner);
  final PlaybackSessionContext context=(PlaybackSessionContext)MiniClientNativeSeekSmoke.field(bridge,"playbackContext");
  final HlsSessionManager.Session producer=(HlsSessionManager.Session)MiniClientNativeSeekSmoke.field(bridge,"hls");
  Fixture()throws Exception{producer.streamPlan=new StreamPlan(StreamOptions.defaults(),new MediaProbe.Info());context.selectCaption("608");bridge.setSageTvClosedCaptionState(0);bridge.selectBrowserCaptions("original","off",-1,-1,"");check(context.captionsOff(),"Off updates both decoder selection and shared caption custody");bridge.reportPresented("original",4000);}
  boolean offer() {PlaybackSessionContext.Token t=context.token();return bridge.timelineSeek(t.sourceGeneration,"local",14000,"original",t.seekGeneration,t.flushGeneration,4000,0,30000);}
  boolean pending(){return bridge.playbackStateJson().contains("\"bufferedSeek\":{");}
  public void close(){factory.releaseAll();owner.close();}
 }
 public static void main(String[] args)throws Exception{
  try(Fixture f=new Fixture()){
   f.producer.producerBuffer=new ProducerBufferGate();
   f.bridge.reportProducerBuffer("wrong",0,60000,false,false,4);
   check(f.producer.producerBuffer.json().contains("\"feedbackSeen\":false"),"wrong producer cannot change flow-control ownership");
   f.bridge.reportProducerBuffer("original",0,60000,false,false,4);
   check(f.producer.producerBuffer.json().contains("\"targetMs\":60000"),"current producer accepts reserve feedback without changing native clocks");
   long generation=f.context.token().seekGeneration;
   check(f.offer()&&f.pending(),"buffered offer accepted only for current source/producer");
   f.bridge.reportProducerBuffer("original",0,120000,false,false,4);
   check(f.producer.producerBuffer.json().contains("\"targetMs\":60000"),"pending seek rejects old state flow-control changes");
   check(f.offer()&&f.factory.starts.isEmpty(),"duplicate accepted local request cannot replay producer work");
   check(!f.bridge.prepareQuality("original",4000,1000,480)&&f.pending(),"quality handoff cannot overlap a local seek offer");
   check(f.factory.starts.isEmpty()&&f.context.token().seekGeneration==generation,"local offer retains producer and caption epoch");
   check(MiniClientNativeSeekSmoke.clock(f.bridge)==14000,"accepted file clock wakes stock before decoder confirmation");
   check(!f.bridge.reportBrowserState("original",4200,640,360,1,false,false),"old state cannot rewind pending accepted clock");
   f.bridge.reportPresented("original",4200);f.bridge.reportPresented("wrong",14000);
   check(f.pending()&&f.bridge.playbackStateJson().contains("\"displayedPositionMs\":null"),"wrong/old frames cannot fake a completed seek");
   f.bridge.reportPresented("original",14100);
   check(!f.pending()&&f.bridge.playbackStateJson().contains("\"bufferedSeekCompleted\":1"),"actual matching target frame completes local transaction");
   check(MiniClientNativeSeekSmoke.clock(f.bridge)==14100&&f.factory.starts.isEmpty(),"actual frame owns final stock clock without a new encoder");
  }
  for(String guard:new String[]{"live","caption","unknown","subtitle","stale-frame","stale-flush","backward","outside","paused","unknown-renderer"}){
   try(Fixture f=new Fixture()){
    long observed=4000,target=14000,end=30000,flush=f.context.token().flushGeneration;
    if(guard.equals("live"))f.producer.activeRecording=true;
    if(guard.equals("caption"))f.bridge.setSageTvClosedCaptionState(1);
    if(guard.equals("unknown"))MiniClientNativeSeekSmoke.field(f.bridge,"sageTvCcStateSeen",false);
    if(guard.equals("subtitle"))f.context.selectSubtitle(2);
    if(guard.equals("stale-frame"))MiniClientNativeSeekSmoke.field(f.bridge,"presentedAtMs",System.currentTimeMillis()-5000);
    if(guard.equals("stale-flush"))flush++;
    if(guard.equals("backward"))target=2000;
    if(guard.equals("outside"))end=14000;
    if(guard.equals("paused"))f.bridge.handle(20,new byte[0]);
    if(guard.equals("unknown-renderer"))MiniClientNativeSeekSmoke.field(f.bridge,"browserCaptionKind","unknown");
    PlaybackSessionContext.Token t=f.context.token();
    check(f.bridge.timelineSeek(t.sourceGeneration,"guard",target,"original",t.seekGeneration,flush,observed,0,end)&&!f.pending(),guard+" retains qualified replacement");
    check(f.factory.started.await(1,java.util.concurrent.TimeUnit.SECONDS),guard+" starts exactly owned replacement");
   }
  }
  try(Fixture f=new Fixture()){
   PlaybackSessionContext.Token t=f.context.token();
   check(f.bridge.timelineSeek(t.sourceGeneration,"ordered_2",14000,"original",t.seekGeneration,t.flushGeneration,4000,0,30000,2),"newer user intent may arrive first");
   check(!f.bridge.timelineSeek(t.sourceGeneration,"ordered_1",24000,"original",t.seekGeneration,t.flushGeneration,4000,0,30000,1),"late older request cannot overwrite newer accepted intent");
   check(f.bridge.timelineSeek(t.sourceGeneration,"ordered_2",14000,"original",t.seekGeneration,t.flushGeneration,4000,0,30000,2)&&f.factory.starts.isEmpty(),"duplicate sequence acknowledges without replay");
   check(f.pending()&&f.bridge.playbackStateJson().contains("\"requestedPositionMs\":14000"),"reordered request retains exact newer buffered target");
  }
  try(Fixture f=new Fixture()){
   MiniClientNativeSeekSmoke.field(f.bridge,"sageTvCcStateSeen",false);
   f.bridge.observeStockCaptionState("wrong",0);f.bridge.observeStockCaptionState("original",null);
   check(!(Boolean)MiniClientNativeSeekSmoke.field(f.bridge,"sageTvCcStateSeen"),"foreign/unknown public caption receipt stays unknown");
   f.bridge.observeStockCaptionState("original",0);check(f.offer()&&f.pending(),"exact supported stock caption read qualifies a wire-missing server");
   f.bridge.observeStockCaptionState("original",0);check(f.pending(),"unchanged caption polling does not flush or retire an accepted seek");
   f.bridge.observeStockCaptionState("original",1);check(!f.pending(),"public caption enable falls back like the wire property");
  }
  try(Fixture f=new Fixture()){
   f.offer();check(!f.bridge.rejectBufferedSeek("old","original"),"stale rejection cannot replay current seek");
   check(f.bridge.rejectBufferedSeek("local","original")&&!f.pending(),"browser range/lifecycle refusal falls back");
   check(!f.bridge.rejectBufferedSeek("local","original"),"duplicate rejection cannot launch another encoder");
  }
  try(Fixture f=new Fixture()){
   f.offer();check(f.bridge.timelineSeek(f.context.token().sourceGeneration,"newer",24000),"newer seek supersedes local offer");
   check(!f.pending()&&!f.bridge.rejectBufferedSeek("local","original"),"late local rejection cannot replace the newer intent");
   f.bridge.reportPresented("original",14000);check(f.bridge.playbackStateJson().contains("\"requestedPositionMs\":24000"),"late local frame cannot complete a newer native transaction");
  }
  try(Fixture f=new Fixture()){
   f.offer();f.bridge.setSageTvClosedCaptionState(1);
   check(!f.pending()&&f.factory.started.await(1,java.util.concurrent.TimeUnit.SECONDS),"caption enable falls back before using retained caption queues");
  }
  try(Fixture f=new Fixture()){
   f.offer();f.bridge.handle(22,new byte[0]);
   check(!f.pending()&&f.factory.starts.isEmpty(),"stock FLUSH cancels local offer without replaying SEEK");
   f.bridge.handle(19,new byte[0]);f.bridge.reportPresented("original",14000);
   check(!f.bridge.playbackStateJson().contains("\"bufferedSeekCompleted\":1"),"STOP rejects late local frames");
  }
  try(Fixture f=new Fixture()){
   f.offer();check(f.factory.started.await(6,java.util.concurrent.TimeUnit.SECONDS),"missing browser acknowledgement has bounded replacement deadline");
   check(!f.pending()&&f.bridge.playbackStateJson().contains("\"bufferedSeekFallbacks\":1"),"timeout retires exactly one offer");
  }
  System.out.println("Buffered seek: "+MiniClientNativeSeekSmoke.checks+" PASS (production custody and fallback)");
 }
}
