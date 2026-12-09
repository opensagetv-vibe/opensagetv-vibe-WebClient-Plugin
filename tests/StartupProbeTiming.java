package org.opensagetv.webplayer;
import java.lang.reflect.*;
import java.util.*;
/** External bounded real GPU capability study, not an installed playback route. */
public final class StartupProbeTiming {
 public static void main(String[] args)throws Exception{
  if(args.length!=1||!args[0].endsWith("/SageTVTranscoder"))throw new IllegalArgumentException("Exact plugin launcher required");
  System.setProperty("sagetv.webplayer.ffmpeg",args[0]);
  Map<String,String> options=new HashMap<String,String>();options.put("encoder","qsv");options.put("videoMode","transcode");options.put("videoKbps","2000");options.put("resolution","480");
  StreamPlan plan=new StreamPlan(StreamOptions.fromMap(options),MediaProbe.parseFfmpeg("Stream #0:0: Video: mpeg2video, yuv420p, 1920x1080, 29.97 fps\nStream #0:1: Audio: ac3, 48000 Hz, stereo, fltp, 192 kb/s"));
  TranscoderManager.clearProbeCache();long began=System.nanoTime();
  TranscoderManager.Probe cold=TranscoderManager.forStream(plan,new EncoderProbeLease());
  long coldMs=(System.nanoTime()-began)/1000000;
  if(!cold.hardware||!cold.hardwareDecode||!cold.hardwareFilters)throw new AssertionError("Expected qualified QSV pipeline");
  Field times=TranscoderManager.class.getDeclaredField("perEncoderAt");times.setAccessible(true);
  @SuppressWarnings("unchecked") Map<String,Long> ages=(Map<String,Long>)times.get(null);
  for(String key:ages.keySet())ages.put(key,System.currentTimeMillis()-600000);
  began=System.nanoTime();TranscoderManager.Probe aged=TranscoderManager.forStream(plan,new EncoderProbeLease());
  long agedMs=(System.nanoTime()-began)/1000000;
  System.out.println("{\"coldMs\":"+coldMs+",\"agedReceiptMs\":"+agedMs+",\"cacheReused\":"+aged.cacheReused+",\"hardware\":"+aged.hardware+",\"decode\":"+aged.hardwareDecode+",\"filters\":"+aged.hardwareFilters+"}");
 }
}
