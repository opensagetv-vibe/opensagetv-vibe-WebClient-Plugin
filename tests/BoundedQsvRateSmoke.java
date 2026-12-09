package org.opensagetv.webplayer;
import java.io.File;
import java.util.*;

/** Native command budget policy only; actual engine/client evidence is separate. */
public final class BoundedQsvRateSmoke {
    static void check(boolean value,String message){if(!value)throw new AssertionError(message);}
    static String value(List<String> args,String key){return args.get(args.indexOf(key)+1);}
    public static void main(String[] unused)throws Exception {
        check(StreamCommand.boundedQsvRate("h264_qsv","Linux",0),"qualified profile missing");
        for(String os:new String[]{"Windows 10","Mac OS X",""})check(!StreamCommand.boundedQsvRate("h264_qsv",os,0),"unqualified platform changed");
        for(String encoder:new String[]{"h264_vaapi","h264_nvenc","libx264","hevc_qsv"})check(!StreamCommand.boundedQsvRate(encoder,"Linux",0),"other encoder changed");
        check(!StreamCommand.boundedQsvRate("h264_qsv","Linux",2),"custom B-frame profile changed");
        MediaProbe.Info source=MediaProbe.parse("streams.stream.0.index=0\nstreams.stream.0.codec_type=video\nstreams.stream.0.codec_name=mpeg2video\nstreams.stream.0.width=1920\nstreams.stream.0.height=1080\nstreams.stream.1.index=1\nstreams.stream.1.codec_type=audio\nstreams.stream.1.codec_name=ac3\n");
        for(String mode:new String[]{"hls","mpegts","websocket"})for(int rate:new int[]{250,550,1000,4000}){
            Map<String,String> values=new HashMap<String,String>();
            values.put("player",mode);values.put("videoMode","transcode");values.put("videoKbps",""+rate);
            values.put("resolution","source");values.put("fps","source");values.put("bFrames","0");
            StreamPlan plan=new StreamPlan(StreamOptions.fromMap(values),source);
            TranscoderManager.Probe probe=new TranscoderManager.Probe(true,"/usr/bin/ffmpeg","test","h264_qsv",true,false,"qsv","test");
            List<String> args=StreamCommand.build(probe,new File("fixture.ts"),false,false,0,new File("build/bounded-rate-policy"),plan);
            check("0".equals(value(args,"-bitrate_limit")),"SDK may silently raise budget");
            check((rate+"k").equals(value(args,"-maxrate")),"CBR ceiling differs from selected budget");
            check((rate*2+"k").equals(value(args,"-bufsize")),"bounded VBV changed");
            check(Collections.frequency(args,"-maxrate")==1,"duplicate ceiling options");
            check(!args.contains("-r"),"Source FPS was silently changed");
        }
        System.out.println("PASS Web bounded Linux QSV12 commands/platform/encoder/B-frame/source-cadence guards");
    }
}
