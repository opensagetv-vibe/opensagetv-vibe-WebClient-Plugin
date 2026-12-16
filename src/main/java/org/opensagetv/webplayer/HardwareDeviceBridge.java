package org.opensagetv.webplayer;

/** Share the optional FFmpeg provider's selected GPU; old providers retain128. */
final class HardwareDeviceBridge {
    interface Read { String get() throws Exception; }
    static boolean ownedDecode(Read read) {
        try { return !"false".equalsIgnoreCase(read.get()); }
        catch(Exception|LinkageError unavailable) { return true; }
    }
    static boolean ownedDecodeEnabled() {
        return ownedDecode(()->{
            Class<?> api=Class.forName("org.opensagetv.vibe.ffmpeg.HardwareDeviceSelection");
            if(((Number)api.getMethod("protocolVersion").invoke(null)).intValue()!=1)throw new IllegalStateException("unsupported_device_protocol");
            return String.valueOf(api.getMethod("ownedStreamHardwareDecode").invoke(null));
        });
    }
    static String choose(String explicit,Read read) {
        // Preserve the existing trusted administrator JVM override.
        if(explicit!=null&&!explicit.trim().isEmpty()) return explicit;
        try {
            String value=read.get();
            if(value!=null&&value.matches("/dev/dri/renderD(?:12[89]|1[3-9][0-9]|2[0-4][0-9]|25[0-5])")) return value;
        } catch(Exception|LinkageError unavailable) { }
        return "/dev/dri/renderD128";
    }
    static String renderDevice() {
        return choose(System.getProperty("sagetv.webplayer.vaapiDevice"),()->{
            Class<?> api=Class.forName("org.opensagetv.vibe.ffmpeg.HardwareDeviceSelection");
            if(((Number)api.getMethod("protocolVersion").invoke(null)).intValue()!=1) throw new IllegalStateException("unsupported_device_protocol");
            return (String)api.getMethod("linuxRenderDevice").invoke(null);
        });
    }
}
