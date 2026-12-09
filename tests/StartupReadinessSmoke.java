package org.opensagetv.webplayer;
import java.io.File;
import java.util.concurrent.*;
/** Readiness has no caption/diagnostic/filesystem lock dependency. */
public final class StartupReadinessSmoke {
 public static void main(String[] args)throws Exception{
  PlaybackSessionContext context=new PlaybackSessionContext();
  HlsSessionManager.Session s=new HlsSessionManager.Session("startup-receipt",1,0,0,0,90000,false,new File("build/startup-readiness-no-files"),StreamOptions.defaults(),context,context.beginSource());
  s.running=true;s.producerPreparing=true;s.segments=0;s.hlsSeconds=0;
  if(!HlsSessionManager.startupJson(s).contains("\"playlistReady\":false"))throw new AssertionError("unpublished media became ready");
  s.playlistReady=true;s.segments=1;s.hlsSeconds=1.001;
  CountDownLatch held=new CountDownLatch(1),release=new CountDownLatch(1);
  Thread blocker=new Thread(()->{synchronized(s.playlist){synchronized(context.cues()){held.countDown();try{release.await(5,TimeUnit.SECONDS);}catch(InterruptedException e){Thread.currentThread().interrupt();}}}},"test-diagnostic-lock");blocker.setDaemon(true);blocker.start();
  try{
   if(!held.await(1,TimeUnit.SECONDS))throw new AssertionError("lock fixture");
   long began=System.nanoTime();String json=HlsSessionManager.startupJson(s);
   if(TimeUnit.NANOSECONDS.toMillis(System.nanoTime()-began)>250)throw new AssertionError("readiness waited on diagnostic locks");
   if(!json.contains("\"startupSnapshotRevision\":1")||!json.contains("\"playlistReady\":true")||!json.contains("\"hlsSeconds\":1.001")||!json.contains("\"producerPreparing\":false")||json.length()>1024||json.contains("subtitleQueues")||json.contains("sourceInfo"))throw new AssertionError(json);
   java.lang.reflect.Field metrics=HlsSessionManager.Session.class.getDeclaredField("metricsAt");metrics.setAccessible(true);
   if(metrics.getLong(s)!=0||s.directory.exists())throw new AssertionError("readiness touched filesystem metrics");
   System.out.println("PASS compact actual readiness: "+json.length()+" bytes, publication guard, no caption/playlist lock or filesystem refresh");
  }finally{release.countDown();blocker.join(1000);}
 }
}
