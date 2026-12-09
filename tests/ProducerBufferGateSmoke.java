package org.opensagetv.webplayer;
import java.io.*;
import java.util.*;
import java.util.concurrent.atomic.AtomicLong;

/** Deterministic flow control and actual blocking-stream ownership tests. */
public final class ProducerBufferGateSmoke {
 static int count;
 static void check(boolean v,String s){if(!v)throw new AssertionError(s);count++;System.out.println("PASS "+s);}
 public static void main(String[] args)throws Exception{
  AtomicLong now=new AtomicLong();ProducerBufferGate g=new ProducerBufferGate(now::get);
  check(!g.wouldBlock(30000)&&g.wouldBlock(34000),"fast initial reserve then bounded legacy lead");
  now.set(10000);check(!g.wouldBlock(43000)&&g.wouldBlock(44000),"legacy browser gets safe wall-rate progress instead of deadlock");
  check(g.report(10000,60000,true,50000),"accept observed source-owned position and target");
  now.set(11000);check(!g.wouldBlock(74000)&&g.wouldBlock(75000),"fresh playing feedback interpolates flow budget only");
  check(g.report(11000,30000,false,50000),"pause accepts bounded target");
  now.set(15000);check(g.wouldBlock(45000),"pause does not continuously consume producer reserve");
  now.set(23000);check(!g.wouldBlock(55000),"stale feedback releases conservative progress rather than permanent freeze");
  check(!g.report(-1,30000,true,50000)&&!g.report(1000000,30000,true,50000)&&!g.report(11000,29999,true,50000)&&!g.report(11000,600001,true,50000),"reject unknown future and out-of-range feedback");
  check(!g.report(1,30000,true,50000),"reject reordered clock regression");
  g.close();check(!g.wouldBlock(Long.MAX_VALUE)&&!g.report(0,30000,true,0),"closed producer cannot reacquire or block");
  now.set(0);ProducerBufferGate nativeRate=new ProducerBufferGate(now::get);
  check(nativeRate.report(0,30000,true,30000,0),"native rate accepts actual empty client buffer");
  check(!nativeRate.wouldBlock(9000)&&nativeRate.wouldBlock(9001),"native rate bounds unfetched old-rate backlog, not client target");
  check(nativeRate.json().contains("\"targetMs\":30000")&&nativeRate.json().contains("\"leadBudgetMs\":6000"),"diagnostics retain desired30s and distinguish encoder lead");
  check(nativeRate.report(4000,30000,true,40000,28000)&&!nativeRate.wouldBlock(34000),"healthy full client reserve retains original production budget");
  check(!nativeRate.report(0,30000,true,40000,600000)&&nativeRate.json().contains("\"bufferedAheadMs\":28000"),"rejected stale clock cannot alter native lead");
  check(nativeRate.report(4000,30000,false,40000,-1)&&!nativeRate.wouldBlock(34000),"missing legacy buffer feedback preserves normal reserve");
  ProducerBufferGate blocked=new ProducerBufferGate();AtomicLong produced=new AtomicLong(90000);
  InputStream stream=blocked.wrap(new ByteArrayInputStream(new byte[]{42}),produced::get);
  AtomicLong value=new AtomicLong(-2);Thread t=new Thread(()->{try{value.set(stream.read());}catch(IOException e){value.set(-3);}});t.start();
  long deadline=System.nanoTime()+2000000000L;while(!blocked.throttled()&&System.nanoTime()<deadline)Thread.sleep(5);
  check(blocked.throttled()&&value.get()==-2,"full reserve blocks the actual auxiliary pipe reader");
  blocked.report(60000,30000,true,90000);t.join(2000);
  check(!t.isAlive()&&value.get()==42,"observed consumption immediately releases the same pipe without encoder restart");
  ProducerBufferGate stopped=new ProducerBufferGate();InputStream old=stopped.wrap(new ByteArrayInputStream(new byte[]{7}),()->90000);
  Thread waiting=new Thread(()->{try{value.set(old.read());}catch(IOException e){value.set(-3);}});waiting.start();
  deadline=System.nanoTime()+2000000000L;while(!stopped.throttled()&&System.nanoTime()<deadline)Thread.sleep(5);
  stopped.close();waiting.join(2000);check(!waiting.isAlive()&&value.get()==-1,"Stop/replacement retires a blocked old drain promptly");
  Map<String,String> prefs=new HashMap<>();prefs.put("videoMode","transcode");prefs.put("captions","off");
  MediaProbe.Info src=new MediaProbe.Info();MediaProbe.Track v=new MediaProbe.Track();v.type="video";v.codec="mpeg2video";v.index=0;v.width=1920;v.height=1080;src.tracks.add(v);
  StreamPlan plan=new StreamPlan(StreamOptions.fromMap(prefs),src);
  TranscoderManager.Probe p=new TranscoderManager.Probe(true,"ffmpeg","test","libx264",false,false,false,"","","test");
  List<String> cmd=StreamCommand.build(p,new File("source.ts"),false,false,120,new File("out"),plan,true);
  check(Collections.frequency(cmd,"pipe:1")==1&&Collections.frequency(cmd,"0:v:0")==2,"captions-Off has one stream-copy backpressure outlet, not a second encode");
  check(Collections.frequency(cmd,"libx264")==1&&cmd.contains("120.000")&&cmd.contains(new File("out","stream.ts").getAbsolutePath()),"same main encoder quality seek and MPEG-TS file output retained");
  System.out.println("Producer flow control: "+count+" PASS");
 }
}
