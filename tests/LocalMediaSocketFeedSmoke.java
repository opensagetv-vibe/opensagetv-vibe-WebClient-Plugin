package org.opensagetv.webplayer;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;

/** Local protocol test only; this is not a GPU bitrate or browser gate. */
public final class LocalMediaSocketFeedSmoke {
    private static void check(boolean ok,String message){if(!ok)throw new AssertionError(message);}
    public static void main(String[] args)throws Exception {
        LocalMediaSocketFeed feed=new LocalMediaSocketFeed();
        check(feed.url().matches("http://127\\.0\\.0\\.1:[0-9]+/[0-9a-f]{32}"),"loopback token URL");
        Thread server=new Thread(()->{try(OutputStream out=feed.accept()){
            out.write("test-payload".getBytes(StandardCharsets.US_ASCII));out.flush();
        }catch(Exception e){throw new AssertionError(e);}});
        server.start();
        HttpURLConnection conn=(HttpURLConnection)new URL(feed.url()).openConnection();
        conn.setConnectTimeout(3000);conn.setReadTimeout(3000);
        check(conn.getResponseCode()==200,"valid one-use HTTP request");
        ByteArrayOutputStream body=new ByteArrayOutputStream();
        try(InputStream in=conn.getInputStream()){byte[] buffer=new byte[64];int n;while((n=in.read(buffer))>=0)body.write(buffer,0,n);}
        check("test-payload".equals(body.toString("US-ASCII")),"media bytes intact");
        server.join(3000);check(!server.isAlive(),"one-use feeder finished");
        feed.close();
        LocalMediaSocketFeed stopped=new LocalMediaSocketFeed();
        Thread waiting=new Thread(()->{try{stopped.accept();throw new AssertionError("closed listener accepted");}
            catch(java.io.IOException expected){}});
        waiting.start();Thread.sleep(50);stopped.close();waiting.join(3000);
        check(!waiting.isAlive(),"stop interrupts blocked accept");
        System.out.println("Local media socket: PASS (loopback, one use, cleanup)");
    }
}
