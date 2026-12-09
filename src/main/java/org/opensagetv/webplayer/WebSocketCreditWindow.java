package org.opensagetv.webplayer;

import java.io.IOException;
import java.util.ArrayDeque;
import java.util.concurrent.Semaphore;
import java.util.concurrent.TimeUnit;

/** Bounded application credit, independent of TCP write completion. */
final class WebSocketCreditWindow {
    static final int CHUNK_BYTES=32768,MAX_FRAMES=32;
    private final Semaphore credit=new Semaphore(MAX_FRAMES);
    private final ArrayDeque<Long> pending=new ArrayDeque<Long>();
    private long sent,acked;private boolean started;
    synchronized void start(long offset,long length,long maximum){
        if(started||offset<0||offset>length||offset>maximum)throw new IllegalArgumentException("Invalid WebSocket byte start");
        sent=acked=offset;started=true;
    }
    void beforeSend(int bytes)throws IOException,InterruptedException{
        if(bytes<=0||bytes>CHUNK_BYTES)throw new IllegalArgumentException("Invalid WebSocket chunk");
        if(!credit.tryAcquire(10,TimeUnit.SECONDS))throw new IOException("WebSocket consumer credit timeout");
        synchronized(this){if(!started)throw new IllegalStateException("WebSocket not started");sent+=bytes;pending.addLast(sent);}
    }
    synchronized void acknowledge(long offset){
        if(!started||offset<acked||offset>sent)throw new IllegalArgumentException("Invalid WebSocket acknowledgement");
        if(offset==acked)return;
        if(!pending.contains(offset))throw new IllegalArgumentException("Unaligned WebSocket acknowledgement");
        int count=0;while(!pending.isEmpty()&&pending.peekFirst()<=offset){pending.removeFirst();count++;}
        acked=offset;credit.release(count);
    }
    synchronized int outstanding(){return pending.size();}
}
