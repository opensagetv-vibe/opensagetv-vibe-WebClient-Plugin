package org.opensagetv.webplayer;

import java.io.Closeable;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.nio.charset.StandardCharsets;
import java.security.SecureRandom;

/** One-use loopback media input. FFmpeg stdin remains available for rate commands. */
final class LocalMediaSocketFeed implements Closeable {
    private final ServerSocket listener;
    private final String token;
    private volatile Socket accepted;

    LocalMediaSocketFeed() throws IOException {
        listener=new ServerSocket(0,1,InetAddress.getByName("127.0.0.1"));
        // Provider capability checks can precede FFmpeg opening its input.
        // The owning session closes the listener immediately on cancellation.
        listener.setSoTimeout(90000);
        byte[] secret=new byte[16];new SecureRandom().nextBytes(secret);
        StringBuilder b=new StringBuilder(32);
        for(byte v:secret)b.append(Character.forDigit((v>>4)&15,16)).append(Character.forDigit(v&15,16));
        token=b.toString();
    }

    String url(){return "http://127.0.0.1:"+listener.getLocalPort()+"/"+token;}

    OutputStream accept() throws IOException {
        if(accepted!=null)throw new IOException("media feed already connected");
        Socket peer=listener.accept();
        try {
            peer.setSoTimeout(5000);
            InputStream in=peer.getInputStream();
            StringBuilder request=new StringBuilder();
            int matching=0;
            while(request.length()<4096 && matching<4){
                int c=in.read();if(c<0)throw new IOException("media request ended");
                request.append((char)c);
                matching=(matching==0&&c=='\r'||matching==2&&c=='\r'||matching==1&&c=='\n'||matching==3&&c=='\n')?matching+1:0;
            }
            if(matching!=4||!request.toString().startsWith("GET /"+token+" HTTP/1."))
                throw new IOException("invalid local media request");
            peer.setSoTimeout(0);
            OutputStream out=peer.getOutputStream();
            out.write("HTTP/1.1 200 OK\r\nContent-Type: video/MP2T\r\nCache-Control: no-store\r\nConnection: close\r\n\r\n".getBytes(StandardCharsets.US_ASCII));
            out.flush();accepted=peer;listener.close();return out;
        }catch(IOException e){try{peer.close();}catch(IOException ignored){}throw e;}
    }

    @Override public void close(){
        try{listener.close();}catch(IOException ignored){}
        if(accepted!=null)try{accepted.close();}catch(IOException ignored){}
    }
}
