package org.opensagetv.webplayer;

import java.io.File;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;

/** Isolated source, ownership, route and fail-closed contract checks. */
public final class SharedMimHlsSessionSmoke {
    private static void check(boolean good,String message){if(!good)throw new AssertionError(message);}
    private static SharedMimHlsSession.Reply reply(int status,String body){return new SharedMimHlsSession.Reply(status,body.getBytes(StandardCharsets.UTF_8));}
    private static HlsSessionManager.Session session(Map<String,String> choices){
        StreamOptions options=StreamOptions.fromMap(choices);
        HlsSessionManager.Session s=new HlsSessionManager.Session("0123456789abcdef0123456789abcdef",1,0,0,12.5,60000,false,new File("."),options);
        MediaProbe.Info info=new MediaProbe.Info();
        MediaProbe.Track video=new MediaProbe.Track();video.type="video";video.codec="mpeg2video";video.index=0;info.tracks.add(video);
        MediaProbe.Track audio=new MediaProbe.Track();audio.type="audio";audio.codec="ac3";audio.index=2;audio.channels=2;info.tracks.add(audio);
        s.streamPlan=new StreamPlan(options,info);return s;
    }
    public static void main(String[] args)throws Exception {
        String before=System.getProperty("sagetv.webplayer.sharedMimSessions");
        System.setProperty("sagetv.webplayer.sharedMimSessions","true");
        try {
            Map<String,String> choices=new HashMap<String,String>();choices.put("player","hls");choices.put("videoMode","transcode");choices.put("audioCodec","aac");
            HlsSessionManager.Session s=session(choices);File source=new File("tests/SharedMimHlsSessionSmoke.java");
            check(SharedMimHlsSession.eligible(s,source,1),"Safe direct source was refused");
            Map<String,String> automatic=new HashMap<String,String>();automatic.put("player","hls");
            check(SharedMimHlsSession.eligible(session(automatic),source,1),
                    "Default Auto processing did not share the proven transcode route");
            automatic.put("player","mpegts");
            check(SharedMimHlsSession.eligible(session(automatic),source,1),
                    "Continuous MPEG-TS omitted from the owned producer route");
            System.setProperty("sagetv.webplayer.sharedMimSessions","false");
            check(!SharedMimHlsSession.eligible(s,source,1),"Administrator opt-out was ignored");
            System.setProperty("sagetv.webplayer.sharedMimSessions","true");
            check(!SharedMimHlsSession.eligible(s,source,2),"Multi-segment source changed route");
            s.activeRecording=true;check(!SharedMimHlsSession.eligible(s,source,1),"Growing source changed route");s.activeRecording=false;
            choices.put("captions","608");check(!SharedMimHlsSession.eligible(session(choices),source,1),"Caption source changed route");choices.remove("captions");
            choices.put("adaptiveQuality","true");check(!SharedMimHlsSession.eligible(session(choices),source,1),"Adaptive source changed route");choices.remove("adaptiveQuality");
            final String token="aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa";
            final int[] starts={0},stops={0};
            SharedMimHlsSession.Exchange exchange=(method,path,limit)->{
                if(path.equals("/v1/capabilities"))return reply(200,"{\"mimDirect\":{\"contractVersion\":1,\"available\":true}}");
                if(path.startsWith("/v1/direct/start?")){
                    starts[0]++;check("POST".equals(method),"Start was not POST");
                    check(path.contains("source="),"Source missing");check(path.contains("audioStreamIndex=2"),"Selected audio lost");
                    check(path.contains("startMs=12500"),"Start position lost");return reply(200,"{\"sessionToken\":\""+token+"\"}");
                }
                if(path.endsWith("/stream.m3u8"))return reply(200,"#EXTM3U\n#EXTINF:1.0,\nseg_000001.ts\n");
                if(path.endsWith("/stream.ts"))throw new AssertionError("Unowned media URL admitted");
                if(path.contains("/status?"))return reply(200,"{\"runtimeBitrateControl\":{\"state\":\"warming\"},\"activeFileApplied\":false,\"state\":\"running\",\"execution\":{\"state\":\"running\",\"path\":\"full_gpu\",\"backend\":\"qsv\",\"encoder\":\"h264_qsv\",\"hardwareDecode\":true,\"hardwareEncode\":true}}");
                if(path.contains("/teardown?")){stops[0]++;return reply(200,"{\"ok\":true}");}
                throw new AssertionError("Unexpected provider path: "+path);
            };
            SharedMimHlsSession shared=SharedMimHlsSession.start(exchange,s,source);
            check(shared!=null&&shared.token.equals(token)&&starts[0]==1,"Provider session did not start once");
            check(shared.media("stream.m3u8").status==200,"Owned media unavailable");
            check("running".equals(shared.state()),"Nested rate state was mistaken for session state");
            SharedMimHlsSession.Status actual=shared.status();
            check("h264_qsv".equals(actual.encoder)&&"qsv".equals(actual.backend)&&actual.hardwareDecode&&actual.hardwareEncode,
                    "Provider execution proof was not mapped");
            try{shared.media("../secret");throw new AssertionError("Traversal admitted");}catch(IOException expected){}
            shared.release();shared.release();check(stops[0]==1,"Teardown replayed");
            SharedMimHlsSession.Exchange absent=(method,path,limit)->reply(200,"{\"mimDirect\":{\"contractVersion\":1,\"available\":false}}");
            check(SharedMimHlsSession.start(absent,s,source)==null,"Missing provider did not fall back");
            SharedMimHlsSession.Exchange unreachable=(method,path,limit)->{throw new IOException("connection refused");};
            check(SharedMimHlsSession.start(unreachable,s,source)==null,"Unreachable provider did not fall back");
            SharedMimHlsSession.Exchange uncertain=(method,path,limit)->path.equals("/v1/capabilities")?
                reply(200,"{\"mimDirect\":{\"contractVersion\":1,\"available\":true}}"):
                reply(200,"{\"ok\":true}");
            try{SharedMimHlsSession.start(uncertain,s,source);throw new AssertionError("Unowned producer result was accepted");}catch(IOException expected){}
            HlsSessionManager.Session ts=session(automatic);
            final int[] continuousStarts={0};
            SharedMimHlsSession.Exchange continuous=(method,path,limit)->{
                if(path.equals("/v1/capabilities"))return reply(200,"{\"mimDirect\":{\"contractVersion\":1,\"available\":true,\"continuousTsRevision\":1,\"continuousTsPort\":31911}}");
                if(path.startsWith("/v1/direct/start?")){
                    check(path.contains("delivery=continuous-ts"),"Continuous delivery request missing");
                    continuousStarts[0]++;return reply(200,"{\"sessionToken\":\""+token+"\"}");
                }
                if(path.contains("/teardown?"))return reply(200,"{}");
                throw new AssertionError("Unexpected continuous provider path: "+path);
            };
            SharedMimHlsSession tsOwner=SharedMimHlsSession.start(continuous,ts,source);
            check(tsOwner!=null&&tsOwner.continuous&&tsOwner.continuousPort==31911&&continuousStarts[0]==1,
                    "Continuous producer was not owned exactly once");
            tsOwner.release();
            SharedMimHlsSession.Exchange oldContinuous=(method,path,limit)->
                reply(200,"{\"mimDirect\":{\"contractVersion\":1,\"available\":true,\"continuousTsRevision\":0}}");
            check(SharedMimHlsSession.start(oldContinuous,ts,source)==null,
                    "Old provider did not retain the Web continuous fallback");
            System.out.println("PASS shared MIM HLS/continuous-TS route eligibility, source/audio/start, token proxy and teardown");
        }finally{if(before==null)System.clearProperty("sagetv.webplayer.sharedMimSessions");else System.setProperty("sagetv.webplayer.sharedMimSessions",before);}
    }
}
