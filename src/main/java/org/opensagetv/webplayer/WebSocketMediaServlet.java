package org.opensagetv.webplayer;

import java.io.*;
import java.net.URI;
import java.nio.ByteBuffer;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;
import javax.servlet.http.*;
import javax.servlet.ServletException;
import org.eclipse.jetty.util.compression.DeflaterPool;
import org.eclipse.jetty.util.compression.InflaterPool;
import org.eclipse.jetty.websocket.api.WebSocketAdapter;
import org.eclipse.jetty.websocket.api.Session;
import org.eclipse.jetty.websocket.servlet.WebSocketServlet;
import org.eclipse.jetty.websocket.servlet.WebSocketServletFactory;
import org.eclipse.jetty.websocket.servlet.ServletUpgradeResponse;

/** Same authenticated Jetty origin, existing exact TS owner, no new producer. */
public final class WebSocketMediaServlet extends WebSocketServlet {
    @Override public void init()throws ServletException{
        // Jetty's context-local compression pools avoid the newer
        // ensurePool(Container) helper missing from SageTV Jetty9.4.44. The
        // WebSocket factory owns their lifecycle; no host library is replaced.
        getServletContext().setAttribute("jetty.websocket.deflater",new DeflaterPool(0,java.util.zip.Deflater.DEFAULT_COMPRESSION,true));
        getServletContext().setAttribute("jetty.websocket.inflater",new InflaterPool(0,true));
        super.init();
    }
    private final AtomicInteger number=new AtomicInteger();
    private final ThreadPoolExecutor workers=new ThreadPoolExecutor(0,16,30,TimeUnit.SECONDS,
        new SynchronousQueue<Runnable>(),r->{Thread t=new Thread(r,"webplayer-ts-ws-"+number.incrementAndGet());t.setDaemon(true);return t;});
    private final ConcurrentHashMap<String,MediaSocket> active=new ConcurrentHashMap<String,MediaSocket>();
    static Object reject(ServletUpgradeResponse response,int status){
        // A status alone is not committed: Jetty replaces a null creator's
        // uncommitted response with503. Preserve the actual refusal reason.
        try{response.sendError(status,"Media upgrade refused");}catch(IOException ignored){response.setSuccess(false);}
        return null;
    }
    static boolean sameOrigin(String origin,String scheme,String host,int port){
        try{URI u=URI.create(origin);int p=u.getPort()<0?("https".equals(u.getScheme())?443:80):u.getPort();
            return u.getUserInfo()==null&&u.getRawQuery()==null&&u.getRawFragment()==null&&
                (u.getRawPath()==null||u.getRawPath().isEmpty())&&scheme.equalsIgnoreCase(u.getScheme())&&
                host.equalsIgnoreCase(u.getHost())&&p==port;
        }catch(RuntimeException e){return false;}
    }
    @Override public void configure(WebSocketServletFactory factory){
        factory.getPolicy().setMaxTextMessageSize(128);factory.getPolicy().setMaxBinaryMessageSize(128);
        factory.getPolicy().setIdleTimeout(20000);
        factory.setCreator((upgrade,response)->{
            HttpServletRequest req=upgrade.getHttpServletRequest();String path=req.getPathInfo();
            if(!sameOrigin(upgrade.getOrigin(),req.getScheme(),req.getServerName(),req.getServerPort()))return reject(response,403);
            if(req.getUserPrincipal()==null)return reject(response,401);
            if(path==null||!path.matches("/[a-f0-9]{32}/stream.ts"))return reject(response,404);
            HlsSessionManager.Session source=HlsSessionManager.get(path.substring(1,33));
            if(source==null||!source.isTs()||!"websocket".equals(source.options.player)||source.stopRequested)return reject(response,404);
            if(!upgrade.hasSubProtocol("vibe-ts-v1"))return reject(response,400);
            // TS is already compressed; permessage-deflate wastes CPU/memory.
            response.setExtensions(java.util.Collections.emptyList());
            response.setAcceptedSubProtocol("vibe-ts-v1");return new MediaSocket(source);
        });
    }
    @Override protected void doGet(HttpServletRequest req,HttpServletResponse resp)throws IOException{
        if("/capabilities".equals(req.getPathInfo())){
            resp.setContentType("application/json");resp.setHeader("Cache-Control","no-store");
            resp.getWriter().write("{\"webSocketMediaRevision\":1,\"maxInFlightBytes\":1048576,\"byteResume\":true,\"adaptive\":false,\"activeSockets\":"+active.size()+",\"activeWriters\":"+workers.getActiveCount()+",\"maxWriters\":16}");
        }else HttpUtil.jsonError(resp,400,"WebSocket upgrade required");
    }
    final class MediaSocket extends WebSocketAdapter {
        final HlsSessionManager.Session source;final WebSocketCreditWindow window=new WebSocketCreditWindow();
        volatile boolean stopped;boolean started;Future<?> task;
        MediaSocket(HlsSessionManager.Session source){this.source=source;}
        @Override public void onWebSocketConnect(Session session){
            super.onWebSocketConnect(session);
            if(active.putIfAbsent(source.id,this)!=null)close(1008,"Stream already attached");
        }
        @Override public synchronized void onWebSocketText(String message){
            if(stopped)return;
            try{
                if(message==null||!message.matches("(?:START|ACK) [0-9]{1,16}"))throw new IllegalArgumentException("Invalid media control");
                long offset=Long.parseLong(message.substring(message.indexOf(' ')+1));
                if(message.startsWith("ACK ")){window.acknowledge(offset);return;}
                if(started||stopped)throw new IllegalArgumentException("Stream already started");
                window.start(offset,source.continuous.length(),source.maxBytes);started=true;
                try{task=workers.submit(()->pump(offset));}catch(RejectedExecutionException full){close(1013,"Media connection limit");}
            }catch(RuntimeException failure){close(1008,"Invalid stream state");}
        }
        void pump(long offset){
            try{
                OutputStream output=new OutputStream(){
                    @Override public void write(int value)throws IOException{throw new IOException("Chunked writes required");}
                    @Override public void write(byte[] b,int at,int length)throws IOException{
                        try{
                            if(stopped||source.stopRequested)throw new IOException("Retired media owner");
                            window.beforeSend(length);
                            getSession().getRemote().sendBytesByFuture(ByteBuffer.wrap(b,at,length)).get(5,TimeUnit.SECONDS);
                        }catch(InterruptedException e){Thread.currentThread().interrupt();throw new IOException("Interrupted media write");}
                        catch(ExecutionException|TimeoutException e){throw new IOException("WebSocket media write failed");}
                    }
                };
                ContinuousFilePump.copy(source.continuous,offset,output,
                    ()->!source.stopRequested&&(source.sharedMim!=null?source.running:source.process!=null&&source.process.isAlive()),
                    ()->stopped||source.stopRequested,
                    n->{source.deliveredBytes+=n;source.lastAccessAt=System.currentTimeMillis();source.lastBrowserMediaReadNs=System.nanoTime();});
                close(1000,"Media complete");
            }catch(InterruptedException e){Thread.currentThread().interrupt();close(1001,"Media interrupted");}
            catch(IOException|RuntimeException e){close(1011,"Media delivery ended");}
        }
        void close(int code,String reason){stopped=true;active.remove(source.id,this);if(getSession()!=null)getSession().close(code,reason);}
        @Override public void onWebSocketClose(int status,String reason){stopped=true;active.remove(source.id,this);if(task!=null)task.cancel(true);super.onWebSocketClose(status,reason);}
        @Override public void onWebSocketError(Throwable cause){close(1011,"Media socket error");}
    }
    @Override public void destroy(){for(MediaSocket socket:active.values())socket.close(1001,"Plugin stopped");workers.shutdownNow();super.destroy();}
}
