package org.opensagetv.webplayer;

import java.io.File;
import java.util.List;

/** Closed profile parsing/negotiation and copy-only command, not disc certification. */
public final class DvdProviderSmoke {
    static void check(boolean value,String why){if(!value)throw new AssertionError(why);System.out.println("PASS "+why);}
    static void reject(String url,boolean ack){try{DvdRepresentation.parse(url,ack);throw new AssertionError("Accepted "+url);}catch(IllegalArgumentException expected){}}
    public static void main(String[] args)throws Exception{
        String url="push:dvd?disc_transport=dvd_mpegts_v1&format=mpegts&clock=nav_v1&spu_ids=32,34&profile=web-mpegts-v1&audio_ids=129,128";
        check(!DvdRepresentation.parse("push:dvd",false).transformed,"Stock bare PS retained");
        check(!DvdRepresentation.parse("push:dvd?disc_transport=native&format=mpegps",false).transformed,"Native provider PS retained");
        reject(url,false);reject(url+"&format=mpegts",true);reject(url.replace("129,128","129,129"),true);
        reject(url.replace("32,34","34,32"),true);reject(url.replace("web-mpegts-v1","unknown"),true);
        DvdRepresentation rep=DvdRepresentation.parse(url,true);
        check(rep.transformed&&rep.audioOrdinal(0xbd80)==1&&rep.audioOrdinal(0xbd81)==0,"Audio maps physical IDs, not discovery order guesses");
        try{rep.audioOrdinal(0xbd82);throw new AssertionError("Absent audio accepted");}catch(IllegalArgumentException expected){}
        check(rep.spuIds[1]==34,"Sparse SPU identity retained");
        DvdNativeSession dvd=new DvdNativeSession();dvd.init(0);dvd.openRepresentation(rep);
        dvd.setStc(java.nio.ByteBuffer.allocate(4).putInt(30000*45).array());dvd.flush();
        byte[] relativePes={0,0,1,(byte)0xe0,0,8,(byte)0x80,(byte)0x80,5,0x21,0,1,0,1};
        dvd.push(java.nio.ByteBuffer.allocate(8+relativePes.length).putInt(relativePes.length).putInt(0x12).put(relativePes).array());
        dvd.updatePlayerClock(0);dvd.updatePlayerClock(1000);
        check(dvd.mediaTimeMs()==31000,"Transcoder-relative PTS cannot overwrite nav_v1 title clock after FLUSH");dvd.close();
        List<String> cmd=TranscoderManager.buildDvdRemuxCommand(new File("/usr/bin/ffmpeg"),1,new File("/tmp/dvd-provider"));
        check("copy".equals(cmd.get(cmd.indexOf("-c:v")+1))&&"copy".equals(cmd.get(cmd.indexOf("-c:a")+1))&&!cmd.contains("-vf")&&!cmd.contains("-hwaccel"),"Provider media never encoded a second time");
        check(cmd.contains("0:a:1?")&&cmd.contains("mpegts"),"Exact audio ordinal and typed TS input");
        try{TranscoderManager.dvdRemuxExecutable();throw new AssertionError("Absent packaging provider guessed another executable");}
        catch(java.io.IOException expected){check(true,"Missing packaging capability fails closed; no global launcher or stock executable guess");}
        String nonce="0123456789abcdef0123456789abcdef";int[] fallback={0},posts={0};
        CompanionDvdClient client=new CompanionDvdClient((method,path)->{
            if(path.contains("fallback=1")){fallback[0]++;return new CompanionDvdClient.Reply(200,"{\"accepted\":true}");}
            if(path.contains("/controls"))return new CompanionDvdClient.Reply(404,"{}");
            if("POST".equals(method)){posts[0]++;check(path.contains("revision=5"),"Revision5 explicitly acknowledged");return new CompanionDvdClient.Reply(200,"{\"accepted\":true}");}
            return new CompanionDvdClient.Reply(200,"{\"protocol\":1,\"profiles\":[\"web-mpegts-v1\"],\"challenge\":\""+nonce+"\"}");
        });
        client.negotiate("da92a86446be",true);check(client.transformed()&&posts[0]==1,"New profile is opt-in per load");
        client.fallbackNative();client.fallbackNative();check(fallback[0]==1&&client.json().contains("native-fallback-queued"),"Fallback is one-shot, independent of bookmark controls");
        client.reset();check(!client.transformed(),"Reset retires transformed lease");
        CompanionDvdClient old=new CompanionDvdClient((method,path)->new CompanionDvdClient.Reply(200,"POST".equals(method)?"{\"accepted\":true}":"{\"protocol\":1,\"profiles\":[\"web-mpegps-v1\"],\"challenge\":\""+nonce+"\"}"));
        old.negotiate("da92a86446be",true);check(old.negotiated()&&!old.transformed(),"Older provider negotiates native PS without false TS support");
        CompanionDvdClient noActions=new CompanionDvdClient((method,path)->{
            if(path.contains("/controls"))throw new java.io.IOException("Optional actions timeout");
            return new CompanionDvdClient.Reply(200,"POST".equals(method)?"{\"accepted\":true}":"{\"protocol\":1,\"profiles\":[\"web-mpegts-v1\"],\"challenge\":\""+nonce+"\"}");
        });
        noActions.negotiate("da92a86446be",true);check(noActions.transformed(),"Optional bookmark timeout cannot erase an acknowledged TS profile");
    }
}
