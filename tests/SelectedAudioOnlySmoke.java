package org.opensagetv.webplayer;

import java.io.File;
import java.util.*;

/** Real command/options policy, not a browser or acoustic playback claim. */
public final class SelectedAudioOnlySmoke {
    static void check(boolean ok,String why){if(!ok)throw new AssertionError(why);}
    static MediaProbe.Info source(){return MediaProbe.parse(
        "streams.stream.0.index=0\nstreams.stream.0.codec_type=video\nstreams.stream.0.codec_name=mpeg2video\n"+
        "streams.stream.1.index=2\nstreams.stream.1.codec_type=audio\nstreams.stream.1.codec_name=ac3\nstreams.stream.1.tags.language=eng\nstreams.stream.1.disposition.default=1\n"+
        "streams.stream.2.index=5\nstreams.stream.2.codec_type=audio\nstreams.stream.2.codec_name=mp2\nstreams.stream.2.tags.language=spa\n");}
    static void oneAudio(StreamOptions opts,int expected,double seek)throws Exception{
        StreamPlan plan=new StreamPlan(opts,source());
        TranscoderManager.Probe probe=new TranscoderManager.Probe(true,"/usr/bin/ffmpeg","test","libx264",false,false,"software","test");
        List<String> command=StreamCommand.build(probe,new File("fixture.ts"),false,false,seek,new File("build/audio-policy-only"),plan);
        List<String> maps=new ArrayList<String>();
        for(int i=0;i+1<command.size();i++)if("-map".equals(command.get(i)))maps.add(command.get(i+1));
        check(plan.audio.index==expected,"selected source identity lost");
        check(Collections.frequency(maps,"0:"+expected)==1,"selected audio must be mapped exactly once");
        check(!maps.contains("0:a?")&&!maps.contains("0:a"),"all-source-audio map is forbidden");
        check(!maps.contains("0:"+(expected==2?5:2)),"unused audio encoded");
    }
    public static void main(String[] args)throws Exception{
        for(String player:new String[]{"hls","mpegts","websocket"}){
            Map<String,String> values=new LinkedHashMap<String,String>();
            values.put("player",player);values.put("videoMode","transcode");values.put("audioCodec","aac");
            values.put("videoKbps","4000");values.put("adaptiveMinimumKbps","250");values.put("adaptiveQuality","false");
            values.put("captions","608");
            StreamOptions auto=StreamOptions.fromMap(values);check(player.equals(auto.player),"transport silently normalized by test");oneAudio(auto,2,0);
            values.put("audioLanguage","es");oneAudio(StreamOptions.fromMap(values),5,0);
            values.put("audioTrack","5");values.put("audioLanguage","eng");
            StreamOptions chosen=StreamOptions.fromMap(values);
            oneAudio(chosen,5,0);oneAudio(chosen,5,120);
            oneAudio(chosen.hlsFallback(),5,120);oneAudio(chosen.transcodeFallback(),5,120);
            oneAudio(chosen.reducedQuality(1000,0),5,120);
            oneAudio(chosen.handoffQuality(3000,0,chosen),5,120);
            values.put("adaptiveQuality","true");chosen=StreamOptions.fromMap(values);
            oneAudio(chosen.adaptiveStart(1000),5,120);
            check(chosen.forNextRecording().audioTrack==-1,"source-only ID leaked to another recording");
            values.put("audioTrack","1");
            try{new StreamPlan(StreamOptions.fromMap(values),source());throw new AssertionError("audio ordinal mistaken for source index");}
            catch(IllegalArgumentException expected){}
        }
        System.out.println("PASS selected-only audio: explicit/default/language, seek, adaptation, recovery and source isolation");
    }
}
