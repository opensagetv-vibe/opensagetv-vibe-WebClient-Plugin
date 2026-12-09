package org.opensagetv.webplayer;
import java.lang.reflect.Method;
import java.util.*;
/** Only a local script hint, never a producer or private stock media command. */
public final class BrowserPrepareSmoke {
 public static void main(String[] args)throws Exception{
  MiniClientSession owner=new MiniClientSession("prepare-test","127.0.0.1","02:00:00:00:01:45",640,360);
  try{
   Method method=MiniClientMediaBridge.class.getDeclaredMethod("prepareBrowser",StreamOptions.class,boolean.class);method.setAccessible(true);
   Map<String,String> values=new HashMap<String,String>();values.put("player","websocket");
   method.invoke(owner.media(),StreamOptions.fromMap(values),false);
   method.invoke(owner.media(),StreamOptions.fromMap(values),true);
   values.put("player","native");values.put("nativeHlsSupported","true");
   method.invoke(owner.media(),StreamOptions.fromMap(values),false);
   List<String> events=owner.pollEvents(500,10);if(events.size()!=3)throw new AssertionError(events);
   if(!events.get(0).contains("\"transport\":\"mpegts\"")||!events.get(1).contains("\"transport\":\"hls\"")||!events.get(2).contains("\"nativeHlsSupported\":true"))throw new AssertionError(events);
   for(String event:events)if(!event.contains("\"type\":\"videoPreparing\"")||event.contains("playlistUrl")||event.contains("hlsSession"))throw new AssertionError(event);
   System.out.println("PASS browser preparation: selected TS/HLS/native hint, DVD HLS, no producer/media URL/control");
  }finally{owner.close();}
 }
}
