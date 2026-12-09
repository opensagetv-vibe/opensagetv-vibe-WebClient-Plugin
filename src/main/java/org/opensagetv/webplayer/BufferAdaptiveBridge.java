package org.opensagetv.webplayer;

/** Optional shared MIM policy, not a second adaptation algorithm. No provider
 * dependency is bundled in this WAR; absence leaves ordinary Fixed playback. */
final class BufferAdaptiveBridge {
    private final Object delegate;
    private static Class<?> provider()throws Exception{
        Class<?> p=Class.forName("org.opensagetv.vibe.ffmpeg.BufferAdaptiveController");
        if(((Number)p.getMethod("protocolVersion").invoke(null)).intValue()!=1)throw new IllegalStateException("unsupported_buffer_protocol");
        return p;
    }
    static boolean available(){try{provider();return true;}catch(Exception|LinkageError missing){return false;}}
    static boolean startupAvailable(){try{return ((Number)provider().getMethod("startupPolicyVersion").invoke(null)).intValue()==1;}catch(Exception|LinkageError missing){return false;}}
    static boolean producerReady(long published,long position,long age,boolean complete,boolean inPlace){
        try{return (Boolean)provider().getMethod("producerReady",long.class,long.class,long.class,boolean.class,boolean.class)
            .invoke(null,published,position,age,complete,inPlace);}
        catch(Exception|LinkageError missing){
            // Optional older providers retain the conservative handoff policy.
            return position>=0&&published>position&&published-position>5000&&(complete||age>=0&&age<=10000);
        }
    }
    static int startup(int min,int max){
        try{return bounded(((Number)provider().getMethod("startupBitrate",int.class,int.class).invoke(null,min,max)).intValue(),min,max);}
        catch(Exception|LinkageError missing){return max;}
    }
    int restart(int confirmed,int min,int max){
        try{return bounded(((Number)delegate.getClass().getMethod("restartBitrate",long.class,int.class).invoke(delegate,System.nanoTime()/1000000L,confirmed)).intValue(),min,max);}
        catch(Exception|LinkageError missing){return max;}
    }
    private static int bounded(int rate,int min,int max){if(rate<min||rate>max)throw new IllegalArgumentException("invalid_startup_rate");return rate;}
    BufferAdaptiveBridge(int min,int max,boolean inPlace)throws Exception{delegate=provider().getConstructor(int.class,int.class,boolean.class).newInstance(min,max,inPlace);}
    void epoch()throws Exception{delegate.getClass().getMethod("epoch").invoke(delegate);}
    String report(long id,long reserve,boolean buffering,boolean eligible,boolean healthy,int current)throws Exception{
        int target=((Number)delegate.getClass().getMethod("observe",long.class,long.class,long.class,boolean.class,boolean.class,boolean.class,int.class)
            .invoke(delegate,System.nanoTime()/1000000L,id,reserve,buffering,eligible,healthy,current)).intValue();
        return (String)delegate.getClass().getMethod("json",long.class,int.class).invoke(delegate,id,target);
    }
}
