package org.opensagetv.webplayer;
import java.util.concurrent.*;
public final class WebSocketMediaSmoke {
    static void check(boolean v){if(!v)throw new AssertionError("WebSocket transport guard");}
    static void rejects(Runnable r){try{r.run();throw new AssertionError("Expected refusal");}catch(IllegalArgumentException expected){}}
    public static void main(String[] args)throws Exception{
        final int[] refused={0};
        javax.servlet.http.HttpServletResponse response=(javax.servlet.http.HttpServletResponse)java.lang.reflect.Proxy.newProxyInstance(WebSocketMediaSmoke.class.getClassLoader(),new Class<?>[]{javax.servlet.http.HttpServletResponse.class},(p,m,a)->{
            if("sendError".equals(m.getName())){refused[0]=(Integer)a[0];return null;}
            if(java.util.Collection.class.isAssignableFrom(m.getReturnType()))return java.util.Collections.emptyList();
            if(m.getReturnType()==boolean.class)return refused[0]!=0;
            if(m.getReturnType()==int.class)return refused[0];return null;
        });
        check(WebSocketMediaServlet.reject(new org.eclipse.jetty.websocket.servlet.ServletUpgradeResponse(response),403)==null);
        check(refused[0]==403);
        check(WebSocketMediaServlet.sameOrigin("http://server:8080","http","server",8080));
        check(WebSocketMediaServlet.sameOrigin("https://server","https","server",443));
        for(String origin:new String[]{"null","http://other:8080","https://server:8080","http://server:8081","http://user@server:8080","http://server:8080/path","http://server:8080?x=1","http://server:8080#x"})
            check(!WebSocketMediaServlet.sameOrigin(origin,"http","server",8080));
        WebSocketCreditWindow w=new WebSocketCreditWindow();
        rejects(()->w.start(-1,100,100));rejects(()->w.start(101,100,100));rejects(()->w.start(100,200,99));
        w.start(0,10000000,10000000);rejects(()->w.start(0,100,100));
        for(int i=0;i<WebSocketCreditWindow.MAX_FRAMES;i++)w.beforeSend(WebSocketCreditWindow.CHUNK_BYTES);
        check(w.outstanding()==32);rejects(()->w.acknowledge(1048577));rejects(()->w.acknowledge(17));
        ExecutorService pool=Executors.newSingleThreadExecutor();Future<?> blocked=pool.submit(()->{try{w.beforeSend(32768);}catch(Exception e){throw new RuntimeException(e);}});
        Thread.sleep(100);check(!blocked.isDone());w.acknowledge(32768);blocked.get(1,TimeUnit.SECONDS);check(w.outstanding()==32);
        w.acknowledge(32768);check(w.outstanding()==32); // duplicate cannot mint credits
        w.acknowledge(1048576+32768);check(w.outstanding()==0);
        rejects(()->w.acknowledge(32768));pool.shutdownNow();
        System.out.println("PASS WebSocket exact origin, byte bounds, 1MiB credit window, backpressure, aligned/duplicate/stale ACK contracts");
    }
}
