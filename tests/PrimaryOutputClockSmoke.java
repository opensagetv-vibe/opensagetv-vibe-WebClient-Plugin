package org.opensagetv.webplayer;
import java.io.*;
import java.nio.file.*;
import java.util.*;
public final class PrimaryOutputClockSmoke {
 static byte[] packet(long pts,int stream){
  byte[] b=new byte[188];Arrays.fill(b,(byte)255);b[0]=0x47;b[1]=0x41;b[2]=0;b[3]=0x10;
  b[4]=0;b[5]=0;b[6]=1;b[7]=(byte)stream;b[8]=0;b[9]=0;b[10]=(byte)0x80;b[11]=(byte)0x80;b[12]=5;
  b[13]=(byte)(0x21|((pts>>>29)&14));b[14]=(byte)(pts>>>22);b[15]=(byte)(1|((pts>>>14)&254));b[16]=(byte)(pts>>>7);b[17]=(byte)(1|((pts<<1)&254));return b;
 }
 static void check(boolean value,String label){if(!value)throw new AssertionError(label);System.out.println("PASS "+label);}
 public static void main(String[] args)throws Exception{
  for(String encoder:new String[]{"h264_nvenc","h264_vaapi"}) {
   check(HlsSessionManager.primaryVideoFlowClock(true,encoder),encoder+" continuous gated path uses real primary video clock");
   check(!HlsSessionManager.primaryVideoFlowClock(false,encoder),encoder+" ungated/HLS path retains its own clock");
  }
  for(String encoder:new String[]{"h264_qsv","h264_amf","libx264","copy","",null})
   check(!HlsSessionManager.primaryVideoFlowClock(true,encoder),"unaffected encoder retains existing metric: "+encoder);
  Path p=Files.createTempFile("primary-output-clock-",".ts");
  try{
   check(MpegTsSeekIndex.observedVideoSpanMs(p.toFile())==-1,"empty output is unknown, not guessed from progress");
   for(long origin:new long[]{90000,(1L<<33)-90000}){
    try(OutputStream out=Files.newOutputStream(p)){
     for(int i=0;i<20;i++){out.write(packet((origin+i*9000)&((1L<<33)-1),0xe0));out.write(packet((origin+9000000)&((1L<<33)-1),0xc0));}
    }
    check(MpegTsSeekIndex.observedVideoSpanMs(p.toFile())==1900,"actual video span excludes far-ahead audio, with origin "+origin);
   }
   Files.write(p,new byte[188*10]);check(MpegTsSeekIndex.observedVideoSpanMs(p.toFile())==-1,"invalid TS cannot invent a clock");
  }finally{Files.deleteIfExists(p);}
 }
}
