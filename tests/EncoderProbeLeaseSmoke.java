package org.opensagetv.webplayer;

import java.lang.reflect.*;
import java.nio.file.*;
import java.util.*;

/** Deterministic cache age/failure/configuration tests, not GPU proof. */
public final class EncoderProbeLeaseSmoke {
 static void check(boolean ok,String message){if(!ok)throw new AssertionError(message);}
 static Object field(String name)throws Exception{Field f=TranscoderManager.class.getDeclaredField(name);f.setAccessible(true);return f.get(null);}
 @SuppressWarnings("unchecked") static void seed(String key,TranscoderManager.Probe p)throws Exception{
  ((Map<String,TranscoderManager.Probe>)field("perEncoder")).put(key,p);
  ((Map<String,Long>)field("perEncoderAt")).put(key,System.currentTimeMillis()-600000);
 }
 static StreamOptions options(String encoder,int rate){Map<String,String> m=new HashMap<>();m.put("player","hls");m.put("encoder",encoder);m.put("videoMode","transcode");m.put("videoKbps",String.valueOf(rate));return StreamOptions.fromMap(m);}
 public static void main(String[] args)throws Exception{
  Path exe=Files.createTempFile("web139-probe-",".sh");String old=System.getProperty("sagetv.webplayer.ffmpeg");
  MiniClientSession owner=null;
  try{
   Files.write(exe,"#!/bin/sh\nprintf 'ffmpeg version probe-fixture\\n'\n".getBytes("UTF-8"));check(exe.toFile().setExecutable(true),"fixture executable");
   System.setProperty("sagetv.webplayer.ffmpeg",exe.toString());TranscoderManager.clearProbeCache();
   StreamOptions o=options("qsv",4000);
   MediaProbe.Info info=MediaProbe.parseFfmpeg("Stream #0:0: Video: mpeg2video, yuv420p, 1280x720, 30 fps");
   StreamPlan plan=new StreamPlan(o,info);
   Method keyMethod=TranscoderManager.class.getDeclaredMethod("encoderKey",java.io.File.class,String.class);keyMethod.setAccessible(true);
   String key=(String)keyMethod.invoke(null,exe.toFile(),o.encoderName());long revision=((Number)field("probeRevision")).longValue();
   TranscoderManager.Probe hardware=new TranscoderManager.Probe(true,exe.toString(),"unit","h264_qsv",true,true,"QSV","test only");
   PlaybackSessionContext context=new PlaybackSessionContext();context.beginSource();EncoderProbeLease lease=context.encoderProbes();
   seed(key,hardware);lease.remember(key,revision,hardware);
   check(TranscoderManager.forStream(plan,lease).hardware,"working connection lost aged capability");
   context.beginSeek();context.beginSource();
   check(TranscoderManager.forStream(plan,context.forkQuality().encoderProbes()).cacheReused,"seek/source/quality lost connection capability");
   check(TranscoderManager.forDvd(o,lease).hardware,"DVD did not share capability");
   check(TranscoderManager.forStream(plan,new EncoderProbeLease()).hardware,"matching positive hardware was needlessly re-probed after idle");
   check(TranscoderManager.forDvd(o,new EncoderProbeLease()).cacheReused,"new DVD connection lost matching hardware receipt");
   TranscoderManager.Probe software=TranscoderManager.softwareFallback(hardware,"unit");
   check(!TranscoderManager.reusableProbe(software,false,System.currentTimeMillis()-600000,System.currentTimeMillis()),"aged software result must retry hardware");
   check(!TranscoderManager.reusableProbe(null,false,null,System.currentTimeMillis()),"missing hardware proof reused");
   check(TranscoderManager.reusableProbe(hardware,false,null,Long.MAX_VALUE),"positive hardware proof expired by time alone");
   seed(key,hardware);lease.remember(key,revision,hardware);TranscoderManager.invalidateStreamProbe(o,lease);
   check(!TranscoderManager.forStream(plan,lease).hardware,"failed hardware was retained");
   seed(key,hardware);lease.remember(key,revision,hardware);TranscoderManager.clearProbeCache();
   check(!TranscoderManager.forStream(plan,lease).hardware,"explicit clear did not invalidate connection");
   revision=((Number)field("probeRevision")).longValue();seed(key,hardware);lease.remember(key,revision,hardware);
   Files.write(exe,"# changed\n".getBytes("UTF-8"),StandardOpenOption.APPEND);
   check(!TranscoderManager.forStream(plan,lease).hardware,"executable change did not invalidate");
   lease.close();lease.remember(key,revision,hardware);check(lease.get(key,revision)==null,"late callback repopulated closed connection");
   owner=new MiniClientSession("probe-config","127.0.0.1","02:00:00:00:01:39",640,360);
   MiniClientMediaBridge bridge=owner.media();Field f=MiniClientMediaBridge.class.getDeclaredField("playbackContext");f.setAccessible(true);
   EncoderProbeLease owned=((PlaybackSessionContext)f.get(bridge)).encoderProbes();bridge.configure(o);owned.remember("sentinel",revision,hardware);
   bridge.configure(options("qsv",2000));check(owned.get("sentinel",revision)==hardware,"bitrate-only update flushed hardware cache");
   bridge.configure(options("nvenc",2000));check(owned.get("sentinel",revision)==null,"hardware setting did not flush cache");
   HlsSessionManager.Session s=new HlsSessionManager.Session("probe-retry",1,0,0,0,90000,false,new java.io.File("build/probe-no-files"),o);
   hardware.cacheReused=true;s.detectedProbe=hardware;
   check(HlsSessionManager.retryCachedProbe(s)&&s.detectedProbe==null,"cached failure did not request fresh probe");
   s.detectedProbe=hardware;check(!HlsSessionManager.retryCachedProbe(s),"failed probe retry loop");
   s.probeRetryTried=false;s.playlistReady=true;check(!HlsSessionManager.retryCachedProbe(s),"published stream reset");
   s.playlistReady=false;s.stopRequested=true;check(!HlsSessionManager.retryCachedProbe(s),"Stop ignored");
   System.out.println("PASS connection hardware cache: aged reuse, new source/seek/DVD, disconnect, failure, explicit clear, executable/config invalidation, bitrate retention and bounded retry");
  }finally{if(owner!=null)owner.close();TranscoderManager.clearProbeCache();if(old==null)System.clearProperty("sagetv.webplayer.ffmpeg");else System.setProperty("sagetv.webplayer.ffmpeg",old);Files.deleteIfExists(exe);}
 }
}
