package org.opensagetv.webplayer;

import java.io.*;
import java.util.function.LongSupplier;

/** Per-producer pipe backpressure, not a bitrate controller or presentation clock.
 * The file writer remains FFmpeg-owned. A bounded auxiliary original-video copy
 * shares its input/mux loop, so withholding reads slows production portably. */
final class ProducerBufferGate implements Closeable {
    private final LongSupplier clock;
    private final long started;
    private long observedAt=-1, position, target=30000, blockedMs,bufferedAhead=-1;
    private boolean playing, closed, throttled;
    ProducerBufferGate(){this(()->System.nanoTime()/1000000L);}
    ProducerBufferGate(LongSupplier clock){this.clock=clock;started=clock.getAsLong();}

    synchronized boolean report(long localMs,long targetMs,boolean advancing,long producedMs){
        if(closed||localMs<0||localMs>producedMs+3000||targetMs<30000||targetMs>600000)return false;
        // Exact producer and seek ownership is checked by the media bridge.
        // Reject stale clock regressions, including an older state HTTP reply.
        if(observedAt>=0&&localMs+1500<position)return false;
        position=Math.max(position,localMs);target=targetMs;playing=advancing;bufferedAhead=-1;
        observedAt=clock.getAsLong();notifyAll();return true;
    }
    synchronized boolean report(long localMs,long targetMs,boolean advancing,long producedMs,long aheadMs){
        if(!report(localMs,targetMs,advancing,producedMs))return false;
        // The desired client reserve stays unchanged. Native bitrate updates
        // cannot rewrite old, undelivered higher-rate segments; bound only
        // that extra encoder lead using existing source-owned buffer feedback.
        if(aheadMs>=0&&aheadMs<=600000)bufferedAhead=aheadMs;
        notifyAll();return true;
    }
    private long leadBudget(){return bufferedAhead<0?target:Math.min(target,Math.max(6000,bufferedAhead+6000));}
    synchronized boolean wouldBlock(long producedMs){
        if(closed)return false;
        long now=clock.getAsLong(),age=observedAt<0?now-started:Math.max(0,now-observedAt);
        // A missing/older/background browser must not deadlock playback. It
        // gets a bounded initial reserve then a conservative wall-rate budget.
        long budget=observedAt<0?Math.max(0,now-started):position+
            (age>10000?age:playing?Math.min(age,10000):0);
        return producedMs>budget+leadBudget()+3000;
    }
    InputStream wrap(InputStream source,LongSupplier produced){
        return new FilterInputStream(source){
            @Override public int read(byte[] bytes,int off,int len)throws IOException{
                if(len==0)return 0;
                synchronized(ProducerBufferGate.this){
                    long began=clock.getAsLong();
                    try{while(!closed&&wouldBlock(produced.getAsLong())){throttled=true;ProducerBufferGate.this.wait(100);}}
                    catch(InterruptedException e){Thread.currentThread().interrupt();throw new InterruptedIOException("Producer drain interrupted");}
                    finally{blockedMs+=Math.max(0,clock.getAsLong()-began);throttled=false;}
                    if(closed)return -1;
                }
                return in.read(bytes,off,len);
            }
            @Override public int read()throws IOException{byte[] b=new byte[1];return read(b,0,1)<0?-1:b[0]&255;}
        };
    }
    synchronized boolean throttled(){return throttled;}
    synchronized boolean closed(){return closed;}
    synchronized String json(){return "{\"revision\":1,\"targetMs\":"+target+",\"throttled\":"+throttled+
        ",\"blockedMs\":"+blockedMs+",\"feedbackSeen\":"+(observedAt>=0)+
        ",\"bufferedAheadMs\":"+bufferedAhead+",\"leadBudgetMs\":"+leadBudget()+"}";}
    @Override public synchronized void close(){closed=true;throttled=false;notifyAll();}
}
