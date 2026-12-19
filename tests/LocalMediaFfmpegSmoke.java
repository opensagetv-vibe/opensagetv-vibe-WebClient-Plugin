package org.opensagetv.webplayer;

import java.io.OutputStream;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Arrays;
import java.util.concurrent.TimeUnit;

/** Actual FFmpeg HTTP-media handshake; not an encoder bitrate qualification. */
public final class LocalMediaFfmpegSmoke {
    public static void main(String[] args)throws Exception {
        if(args.length!=2)throw new IllegalArgumentException("ffmpeg and fixture required");
        try(LocalMediaSocketFeed feed=new LocalMediaSocketFeed()) {
            Process process=new ProcessBuilder(Arrays.asList(args[0],"-hide_banner","-loglevel","error","-i",feed.url(),
                    "-map","0:v:0","-f","null","-"))
                    .redirectErrorStream(true).start();
            java.util.concurrent.atomic.AtomicReference<Throwable> feedError=new java.util.concurrent.atomic.AtomicReference<>();
            Thread feeder=new Thread(()->{try(OutputStream out=feed.accept()){
                Files.copy(Paths.get(args[1]),out);
            }catch(Exception e){feedError.set(e);}});
            feeder.start();
            if(!process.waitFor(30,TimeUnit.SECONDS)){process.destroyForcibly();throw new AssertionError("FFmpeg input timed out");}
            feeder.join(3000);
            if(feeder.isAlive()||feedError.get()!=null||process.exitValue()!=0)
                throw new AssertionError("FFmpeg could not decode loopback media: "+feedError.get());
            System.out.println("Local FFmpeg media input: PASS (decoded source recording)");
        }
    }
}
