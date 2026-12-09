package org.opensagetv.webplayer;

import java.util.*;

/** Closed optional stock-plugin wire contract, never a URL/file resolver.
 * Native authored PS remains the default. Only an acknowledged revision5 load
 * can deliver the provider's H.264/AAC TS with physical source-ID inventories. */
final class DvdRepresentation {
    static final DvdRepresentation NATIVE=new DvdRepresentation(false,new int[0],new int[0]);
    final boolean transformed;
    final int[] audioIds,spuIds;
    private DvdRepresentation(boolean transformed,int[] audio,int[] spu){this.transformed=transformed;audioIds=audio;spuIds=spu;}
    static DvdRepresentation parse(String url,boolean qualified){
        if(url==null||url.length()>1024||!url.toLowerCase(Locale.ROOT).startsWith("push:dvd"))throw new IllegalArgumentException("Invalid DVD representation");
        int q=url.indexOf('?');if(q<0){if(!"push:dvd".equalsIgnoreCase(url))throw new IllegalArgumentException("Invalid DVD representation");return NATIVE;}
        if(!"push:dvd".equalsIgnoreCase(url.substring(0,q)))throw new IllegalArgumentException("Invalid DVD representation");
        Map<String,String> values=new HashMap<String,String>();
        for(String part:url.substring(q+1).split("&",-1)){
            String[] pair=part.split("=",-1);
            if(pair.length!=2||!Arrays.asList("disc_transport","format","clock","spu_ids","audio_ids","profile").contains(pair[0])||values.put(pair[0],pair[1])!=null)throw new IllegalArgumentException("Invalid DVD representation field");
        }
        if("mpegps".equals(values.get("format"))&&("native".equals(values.get("disc_transport"))||"dvd_mim_copy_v1".equals(values.get("disc_transport"))))return NATIVE;
        if(!qualified||values.size()!=6||!"mpegts".equals(values.get("format"))||!"dvd_mpegts_v1".equals(values.get("disc_transport"))||!"nav_v1".equals(values.get("clock"))||!"web-mpegts-v1".equals(values.get("profile")))throw new IllegalArgumentException("Unnegotiated DVD representation");
        return new DvdRepresentation(true,ids(values.get("audio_ids"),8,false),ids(values.get("spu_ids"),32,true));
    }
    private static int[] ids(String text,int bound,boolean spu){
        if(text==null||text.length()>160)throw new IllegalArgumentException("Invalid DVD inventory");
        if(text.isEmpty())return new int[0];String[] parts=text.split(",",-1);if(parts.length>bound)throw new IllegalArgumentException("DVD inventory bound");
        int[] result=new int[parts.length];Set<Integer> seen=new HashSet<Integer>();int prior=31;
        for(int i=0;i<parts.length;i++){
            if(!parts[i].matches("[0-9]{1,3}"))throw new IllegalArgumentException("Invalid DVD identity");int id=Integer.parseInt(parts[i]);
            if(!seen.add(id)||(spu?(id<=prior||id>63):!((id>=128&&id<=143)||(id>=160&&id<=167)||(id>=448&&id<=479))))throw new IllegalArgumentException("Invalid DVD identity");
            result[i]=id;prior=id;
        }return result;
    }
    int audioOrdinal(int wire){
        if(wire<0)return 0;
        String raw=DvdAudioStreamCode.decode(wire).ffmpegStreamId();if(raw.isEmpty())throw new IllegalArgumentException("Unsupported DVD audio identity");
        int id=Integer.decode(raw);for(int i=0;i<audioIds.length;i++)if(audioIds[i]==id)return i;
        throw new IllegalArgumentException("Selected DVD audio absent from provider inventory");
    }
    int subtitleOrdinal(int selector){int physical=DvdSpuSession.physicalStream(selector);for(int i=0;i<spuIds.length;i++)if(spuIds[i]==physical)return i;return -1;}
    String json(){return "{\"contractVersion\":1,\"representation\":\""+(transformed?"transformed_main_feature":"native_interactive")+"\",\"input\":\""+(transformed?"mpegts":"mpegps")+"\",\"providerTransport\":\""+(transformed?"dvd_mpegts_v1":"native")+"\",\"sourceAudioIds\":"+Arrays.toString(audioIds)+",\"sourceSpuIds\":"+Arrays.toString(spuIds)+"}";}
}
