package org.opensagetv.webplayer;
import java.lang.reflect.Field;
import java.util.Map;
/** Real public servlet actions with owned fixture registry, no stock Core. */
public final class BufferedSeekServletSmoke {
 static int count;
 static void check(boolean ok,String why){if(!ok)throw new AssertionError(why);count++;System.out.println("PASS "+why);}
 static HlsControlProfileSmoke.Exchange request(String action,String session){
  HlsControlProfileSmoke.Exchange e=new HlsControlProfileSmoke.Exchange();e.params.put("action",action);e.params.put("session",session);return e;
 }
 @SuppressWarnings("unchecked") public static void main(String[] args)throws Exception{
  MiniClientServlet servlet=new MiniClientServlet();
  for(String action:new String[]{"timelineSeek","bufferedSeekRejected"}){
   HlsControlProfileSmoke.Exchange e=request(action,"absent");servlet.doGet(e.request,e.response);check(e.status==405,action+" is never a GET mutation");
   e=request(action,"absent");servlet.doPost(e.request,e.response);check(e.status==404,action+" requires the owned session");
  }
  Field field=MiniClientSessionManager.class.getDeclaredField("SESSIONS");field.setAccessible(true);
  Map<String,MiniClientSession> sessions=(Map<String,MiniClientSession>)field.get(null);
  try(BufferedSeekSmoke.Fixture f=new BufferedSeekSmoke.Fixture()){
   sessions.put(f.owner.id(),f.owner);
   try{
    HlsControlProfileSmoke.Exchange e=request("timelineSeek",f.owner.id());e.params.put("sourceGeneration","invalid");servlet.doPost(e.request,e.response);
    check(e.status==400&&f.factory.starts.isEmpty(),"invalid public source token never reaches producer work");
    e=request("timelineSeek",f.owner.id());e.params.put("sourceGeneration","999");e.params.put("requestId","stale");e.params.put("timeMs","14000");servlet.doPost(e.request,e.response);
    check(e.status==200&&e.body.toString().contains("\"ok\":false")&&f.factory.starts.isEmpty(),"stale public source is refused without replacement");
    f.offer();e=request("bufferedSeekRejected",f.owner.id());e.params.put("requestId","old");e.params.put("expectedHlsSession","original");servlet.doPost(e.request,e.response);
    check(e.body.toString().contains("\"ok\":false")&&f.pending(),"stale HTTP rejection preserves current local offer");
    e=request("bufferedSeekRejected",f.owner.id());e.params.put("requestId","local");e.params.put("expectedHlsSession","original");servlet.doPost(e.request,e.response);
    check(e.body.toString().contains("\"ok\":true")&&!f.pending(),"exact HTTP rejection uses one qualified replacement");
   }finally{sessions.remove(f.owner.id());}
  }
  System.out.println("Buffered seek servlet: "+count+" PASS");
 }
}
