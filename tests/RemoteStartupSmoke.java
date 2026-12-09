package org.opensagetv.webplayer;

import java.lang.reflect.Field;
import java.util.LinkedHashMap;
import java.util.Map;

/** Actual shared policy + real MiniClient seek glue; fake producer, not media proof. */
public final class RemoteStartupSmoke {
 static void set(Object o,String key,Object value)throws Exception{Field f=o.getClass().getDeclaredField(key);f.setAccessible(true);f.set(o,value);}
 static Object get(Object o,String key)throws Exception{Field f=o.getClass().getDeclaredField(key);f.setAccessible(true);return f.get(o);}
 static void check(boolean condition,String message){if(!condition)throw new AssertionError(message);}
 public static void main(String[] args)throws Exception{
  Map<String,String> values=new LinkedHashMap<>();values.put("adaptiveQuality","true");values.put("adaptiveMinimumKbps","500");values.put("videoKbps","4000");values.put("videoMode","transcode");
  StreamOptions maximum=StreamOptions.fromMap(values);
  boolean capable=BufferAdaptiveBridge.startupAvailable();
  check(!BufferAdaptiveBridge.producerReady(11000,10000,0,false,true),"no in-place update at publication tail");
  check(BufferAdaptiveBridge.producerReady(14000,10000,0,false,true)==capable,"optional readiness keeps old conservative fallback");
  check(!BufferAdaptiveBridge.producerReady(14000,10000,10001,false,true),"stale producer cannot adapt");
  check(BufferAdaptiveBridge.startup(500,4000)==(capable?1000:4000),"capability seed/fallback");
  StreamOptions seed=maximum.adaptiveStart(1000);
  check(seed.videoKbps==1000&&seed.videoCeilingKbps==4000&&maximum.videoKbps==4000,"seed must not cap recovery or alter maximum");
  check(StreamOptions.defaults().adaptiveStart(1000).videoKbps==8000,"Fixed changed");
  values.put("videoMode","copy");check(StreamOptions.fromMap(values).adaptiveStart(1000).videoKbps==4000,"Copy changed");values.put("videoMode","transcode");
  values.put("videoMode","auto");StreamOptions auto=StreamOptions.fromMap(values).adaptiveStart(1000);
  MediaProbe.Info compatible=MediaProbe.parseFfmpeg("Stream #0:0: Video: h264 (High), yuv420p(progressive), 1280x720, 30 fps\nStream #0:1: Audio: aac, 48000 Hz, stereo");
  check(auto.videoKbps==1000&&new StreamPlan(auto,compatible).copyVideo,"Auto compatible copy must remain Copy, not a forced transcode");values.put("videoMode","transcode");
  try{maximum.adaptiveStart(450);throw new AssertionError("invalid floor accepted");}catch(IllegalArgumentException expected){}
  if(!capable){System.out.println("PASS old/missing provider holds Fixed maximum; no new capability required");return;}
  BufferAdaptiveBridge policy=new BufferAdaptiveBridge(500,4000,true);Object delegate=get(policy,"delegate");
  long now=System.nanoTime()/1000000L;
  for(int i=0;i<3;i++)delegate.getClass().getMethod("observe",long.class,long.class,long.class,boolean.class,boolean.class,boolean.class,int.class).invoke(delegate,now-6000+i*3000,i+1L,12000L,false,true,true,2000);
  final java.util.concurrent.atomic.AtomicReference<StreamOptions> launched=new java.util.concurrent.atomic.AtomicReference<>();
  MiniClientMediaBridge.NativeSeekFactory factory=new MiniClientMediaBridge.NativeSeekFactory(){
   public HlsSessionManager.Session start(int id,int seg,long time,StreamOptions opts,PlaybackSessionContext context,PlaybackSessionContext.Token token){launched.set(opts);return new HlsSessionManager.Session("remote-seek",id,seg,0,time/1000.0,90000,false,new java.io.File("build/remote-startup-no-files"),opts,context,token);}
   public void stop(HlsSessionManager.Session s){}
  };
  MiniClientSession owner=new MiniClientSession("remote-policy","127.0.0.1","02:00:00:00:01:38",640,360,false,false,factory);
  MiniClientMediaBridge bridge=owner.media();PlaybackSessionContext context=(PlaybackSessionContext)get(bridge,"playbackContext");context.beginSource();
  try{
   set(bridge,"mediaId",1);set(bridge,"durationMs",90000L);set(bridge,"activeOptions",maximum);set(bridge,"configured",maximum);set(bridge,"adaptiveController",policy);set(bridge,"adaptiveSource",context.token().sourceGeneration);
   check(bridge.timelineSeek(context.token().sourceGeneration,"remote_test",15000),"seek refused");
   long end=System.nanoTime()+3000000000L;while(launched.get()==null&&System.nanoTime()<end)Thread.sleep(5);
   check(launched.get()!=null&&launched.get().videoKbps==2000&&launched.get().videoCeilingKbps==4000,"seek lost safe rate/ceiling");
   check(((StreamOptions)get(bridge,"activeOptions")).videoKbps==4000,"seek changed selected maximum");
   check(bridge.playbackStateJson().contains("same-source-safe-rate"),"missing honest reason");
  }finally{owner.close();}
  System.out.println("PASS native seek retains healthy same-source rate, original ceiling/options and optional capability");
 }
}
