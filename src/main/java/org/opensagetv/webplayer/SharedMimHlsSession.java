package org.opensagetv.webplayer;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.IOException;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.Proxy;
import java.net.URL;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Optional, server-local MIM producer. A Web session owns exactly one provider token.
 * The token never reaches the browser; Web serves only its own session URLs. */
final class SharedMimHlsSession {
    interface Exchange { Reply call(String method,String path,int limit)throws IOException; }
    static final class Reply {
        final int status;final byte[] body;
        Reply(int status,byte[] body){this.status=status;this.body=body;}
        String text(){return new String(body,StandardCharsets.UTF_8);}
    }
    private static final Pattern TOKEN=Pattern.compile("\\\"sessionToken\\\"\\s*:\\s*\\\"([0-9a-f]{64})\\\"");
    private static final Pattern STATE=Pattern.compile("\\\"state\\\"\\s*:\\s*\\\"([a-z_-]{1,32})\\\"");
    private static final Pattern EXECUTION=Pattern.compile("\\\"execution\\\"\\s*:\\s*\\{([^{}]{0,2048})\\}");
    private static final Pattern CAPABILITY=Pattern.compile("\\\"mimDirect\\\"\\s*:\\s*\\{([^{}]{0,4096})\\}");
    private static final Pattern SEGMENT=Pattern.compile("seg_[0-9]{6}\\.ts");
    private final Exchange exchange;
    final String token;
    final boolean continuous;
    final int continuousPort;
    private volatile boolean released;
    static final class Status {
        final String state,encoder,backend,path;
        final boolean hardwareDecode,hardwareEncode;
        Status(String state,String encoder,String backend,String path,boolean hardwareDecode,boolean hardwareEncode){
            this.state=state;this.encoder=encoder;this.backend=backend;this.path=path;
            this.hardwareDecode=hardwareDecode;this.hardwareEncode=hardwareEncode;
        }
    }

    private SharedMimHlsSession(Exchange exchange,String token,boolean continuous,int continuousPort){
        this.exchange=exchange;this.token=token;this.continuous=continuous;this.continuousPort=continuousPort;
    }

    /** This first route is deliberately narrower than either client's feature set.
     * Unsupported Web choices must remain on the existing Web producer. */
    static boolean eligible(HlsSessionManager.Session s,File source,int segments) {
        StreamOptions o=s.options;StreamPlan p=s.streamPlan;
        if(!Boolean.parseBoolean(System.getProperty("sagetv.webplayer.sharedMimSessions","true"))||s.dvdSource!=null||
                o==null||p==null||source==null||!source.isFile()||!source.canRead()||
                segments!=1||s.firstSegment!=0||s.activeRecording||p.copyVideo||
                !("transcode".equals(o.videoMode)||"auto".equals(o.videoMode))||
                !("aac".equals(o.audioCodec)||
                  "auto".equals(o.audioCodec)&&"aac".equals(p.audioEncoder)&&!p.copyAudio)||
                !"source".equals(o.audioChannels)&&!"2".equals(o.audioChannels)||
                o.audioOffsetMs!=0||o.adaptiveQuality||o.runtimeBitrateControl||
                !"off".equals(o.captions)||!"off".equals(o.captionAuthority)||
                !"off".equals(o.subtitleMode)||!"source".equals(o.fps)||
                !"auto".equals(o.deinterlaceFilter)||o.keyFrameSeconds!=1||o.bFrames!=0||
                !o.audioLanguage.isEmpty()||!"default".equals(o.audioFallback)||
                !("auto".equals(o.encoder)||"software".equals(o.encoder))||
                !("source".equals(o.resolution)||"720".equals(o.resolution)||"1080".equals(o.resolution))||
                !(o.audioKbps==96||o.audioKbps==112||o.audioKbps==128||o.audioKbps==160||o.audioKbps==192))return false;
        return true;
    }

    /** A negative or unreachable capability probe is an ordinary fallback. Once start is sent,
     * uncertainty is an error, never permission to allocate a second encoder. */
    static SharedMimHlsSession start(Exchange exchange,HlsSessionManager.Session s,File source)throws IOException {
        Reply caps;
        try{caps=exchange.call("GET","/v1/capabilities",8192);}
        catch(IOException unavailable){return null;}
        Matcher section=CAPABILITY.matcher(caps.text());
        if(caps.status!=200||!section.find()||!section.group(1).matches("(?s).*\\\"available\\\"\\s*:\\s*true.*")||
                !section.group(1).matches("(?s).*\\\"contractVersion\\\"\\s*:\\s*1(?:\\D|$).*") )return null;
        StreamOptions o=s.options;
        boolean continuous=o.ts();
        int continuousPort=0;
        if(continuous){
            Matcher revision=Pattern.compile("\\\"continuousTsRevision\\\"\\s*:\\s*1(?:\\D|$)").matcher(section.group(1));
            Matcher port=Pattern.compile("\\\"continuousTsPort\\\"\\s*:\\s*([0-9]{1,5})").matcher(section.group(1));
            if(!revision.find()||!port.find())return null;
            continuousPort=Integer.parseInt(port.group(1));
            if(continuousPort<1024||continuousPort>65535)return null;
        }
        StringBuilder path=new StringBuilder("/v1/direct/start?source=").append(enc(source.getCanonicalPath()))
            .append("&mode=transcode&hlsProfile=responsive&active=false&startMs=").append(Math.round(s.startSeconds*1000.0))
            .append("&deinterlace=").append(enc(o.deinterlace))
            .append("&videoKbps=").append(o.videoKbps)
            .append("&outputRevision=1&encoderPolicy=").append("software".equals(o.encoder)?"software":"prefer_hardware")
            .append("&hardwareBackend=auto&videoCodec=h264&resolution=").append("source".equals(o.resolution)?"SOURCE":o.resolution)
            .append("&frameRate=SOURCE&audioCodec=aac&audioKbps=").append(o.audioKbps)
            .append("&audioChannels=").append("source".equals(o.audioChannels)?"":"2")
            .append("&container=mpegts&remux=needed&audioSelectionRevision=1&audioStreamIndex=")
            .append(s.streamPlan.audio==null?-1:s.streamPlan.audio.index);
        if(continuous)path.append("&delivery=continuous-ts");
        Reply started=exchange.call("POST",path.toString(),16384);
        if(started.status!=200)throw new IOException("shared_mim_start_refused_"+started.status);
        Matcher token=TOKEN.matcher(started.text());
        if(!token.find())throw new IOException("shared_mim_start_missing_owner_token");
        return new SharedMimHlsSession(exchange,token.group(1),continuous,continuousPort);
    }

    HttpURLConnection openContinuous()throws IOException {
        if(released||!continuous||continuousPort<1024)throw new IOException("shared_mim_continuous_unavailable");
        HttpURLConnection connection=(HttpURLConnection)new URL("http://127.0.0.1:"+continuousPort+
                "/v1/direct/media/"+token+"/stream.ts?offset=0").openConnection(Proxy.NO_PROXY);
        connection.setInstanceFollowRedirects(false);
        connection.setConnectTimeout(1500);connection.setReadTimeout(25000);
        if(connection.getResponseCode()!=200){int status=connection.getResponseCode();connection.disconnect();
            throw new IOException("shared_mim_continuous_http_"+status);}
        if(!token.equals(connection.getHeaderField("X-Vibe-Epoch"))){connection.disconnect();
            throw new IOException("shared_mim_continuous_wrong_epoch");}
        return connection;
    }

    Reply media(String filename)throws IOException {
        if(released||!("stream.m3u8".equals(filename)||SEGMENT.matcher(filename).matches()))
            throw new IOException("shared_mim_media_unavailable");
        return exchange.call("GET","/v1/direct/media/"+token+"/"+filename,
                "stream.m3u8".equals(filename)?65536:16*1024*1024);
    }
    Status status()throws IOException {
        Reply status=exchange.call("GET","/v1/direct/status?token="+token,32768);
        if(status.status!=200)throw new IOException("shared_mim_status_"+status.status);
        // The response also contains nested rate-control and execution states.
        // Read only the session state following its active-file field.
        String body=status.text();int anchor=body.indexOf("\"activeFileApplied\":");
        Matcher match=STATE.matcher(anchor<0?"":body.substring(anchor));
        String state=match.find()?match.group(1):"unknown";
        Matcher execution=EXECUTION.matcher(body);
        String details=execution.find()?execution.group(1):"";
        return new Status(state,string(details,"encoder"),string(details,"backend"),
                string(details,"path"),bool(details,"hardwareDecode"),bool(details,"hardwareEncode"));
    }
    String state()throws IOException{return status().state;}
    private static String string(String json,String key){
        Matcher value=Pattern.compile("\\\""+key+"\\\"\\s*:\\s*\\\"([a-zA-Z0-9_-]{0,128})\\\"").matcher(json);
        return value.find()?value.group(1):"";
    }
    private static boolean bool(String json,String key){
        return Pattern.compile("\\\""+key+"\\\"\\s*:\\s*true(?:[,}\\s]|$)").matcher(json).find();
    }
    synchronized void release()throws IOException {
        if(released)return;
        Reply reply=exchange.call("POST","/v1/direct/teardown?token="+token,4096);
        if(reply.status!=200&&reply.status!=404)throw new IOException("shared_mim_teardown_"+reply.status);
        released=true;
    }
    private static String enc(String value)throws IOException{return URLEncoder.encode(value,"UTF-8");}
    static Reply loopback(String method,String path,int limit)throws IOException {
        int port=Integer.getInteger("sagetv.webplayer.sharedMimApiPort",31910);
        if(port<1||port>65535||path==null||!path.startsWith("/v1/"))throw new IOException("shared_mim_api_unavailable");
        HttpURLConnection c=(HttpURLConnection)new URL("http://127.0.0.1:"+port+path).openConnection(Proxy.NO_PROXY);
        c.setInstanceFollowRedirects(false);c.setConnectTimeout(500);c.setReadTimeout(4000);c.setRequestMethod(method);
        try {
            int status=c.getResponseCode();InputStream input=status>=400?c.getErrorStream():c.getInputStream();
            ByteArrayOutputStream bytes=new ByteArrayOutputStream();
            if(input!=null)try(InputStream stream=input){byte[] chunk=new byte[8192];int n;
                while((n=stream.read(chunk))>=0){if(bytes.size()+n>limit)throw new IOException("shared_mim_response_too_large");bytes.write(chunk,0,n);}}
            return new Reply(status,bytes.toByteArray());
        }finally{c.disconnect();}
    }
}
