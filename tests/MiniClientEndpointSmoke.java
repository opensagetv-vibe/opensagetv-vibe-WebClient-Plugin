package org.opensagetv.webplayer;

import java.io.IOException;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;

/** Real servlet/socket regression with a synthetic SageTV peer, not hardware qualification. */
public final class MiniClientEndpointSmoke {
    static int checks;
    static void check(boolean ok, String why) {
        if (!ok) throw new AssertionError(why);
        checks++;
        System.out.println("PASS " + why);
    }
    static final class Api implements MiniClientEndpoint.ServerApi {
        final Object client;
        final String address;
        int clientCalls, addressCalls;
        boolean unavailable;
        Api(Object client, String address) { this.client = client; this.address = address; }
        public Object isClient() throws Exception {
            clientCalls++;
            if (unavailable) throw new ClassNotFoundException("synthetic standalone Jetty");
            return client;
        }
        public String serverAddress() { addressCalls++; return address; }
    }
    static HlsControlProfileSmoke.Exchange start(String server) {
        HlsControlProfileSmoke.Exchange e = new HlsControlProfileSmoke.Exchange();
        e.params.put("clientId", "020000000170");
        if (server != null) e.params.put("server", server);
        return e;
    }
    public static void main(String[] args) throws Exception {
        Api local = new Api(Boolean.FALSE, "sagetest.invalid");
        check("127.0.0.1".equals(MiniClientEndpoint.resolve("  ", local)) && local.addressCalls == 0,
                "confirmed server never resolves its advertised hostname");
        Api remote = new Api(Boolean.TRUE, "remote.example:32099");
        check("remote.example:32099".equals(MiniClientEndpoint.resolve(null, remote)),
                "client JVM retains advertised remote address and port");
        Api unknown = new Api(null, "legacy.example:32099"); unknown.unavailable = true;
        check("legacy.example:32099".equals(MiniClientEndpoint.resolve("", unknown)),
                "unavailable local API retains advertised-address compatibility");
        Api explicit = new Api(Boolean.FALSE, "unused.invalid");
        check("remote.example:32100".equals(MiniClientEndpoint.resolve(" remote.example:32100 ", explicit))
                && explicit.clientCalls == 0 && explicit.addressCalls == 0,
                "explicit target bypasses default discovery without changing port");
        for (Object client : new Object[]{null, Boolean.TRUE, "false"}) {
            try {
                MiniClientEndpoint.resolve("", new Api(client, ""));
                throw new AssertionError("unknown/remote locality silently used loopback");
            } catch (IOException expected) {
                check(expected.getMessage().contains("address is unavailable"), "missing locality/address fails visibly");
            }
        }

        // The advertised hostname is deliberately invalid. A server-hosted Web
        // session still reaches the local listener, but with a distinct peer
        // address so stock SageTV classifies it as a client UI, not a server UI.
        ExecutorService worker = Executors.newSingleThreadExecutor();
        try (ServerSocket listener = new ServerSocket(31099, 5, InetAddress.getByName("127.0.0.1"))) {
            listener.setSoTimeout(3000);
            Future<?> peer = worker.submit(() -> {
                try (Socket media = listener.accept(); Socket graphics = acceptMediaThenGraphics(media, listener)) {
                    check("127.0.0.2".equals(media.getInetAddress().getHostAddress())
                            && "127.0.0.2".equals(graphics.getInetAddress().getHostAddress())
                            && !media.getInetAddress().equals(media.getLocalAddress()),
                            "both local MiniClient sockets use the client-only loopback peer");
                    byte[] header = MiniClientRecoverySmoke.bytes(graphics.getInputStream(), 8);
                    check(header[7] == 0, "default servlet opens graphics after media");
                    graphics.getOutputStream().write(0); graphics.getOutputStream().flush();
                    check(graphics.getInputStream().read() == -1 && media.getInputStream().read() == -1,
                            "rejected graphics handshake closes both sockets");
                    listener.setSoTimeout(200);
                    try (Socket unexpected = listener.accept()) { throw new AssertionError("startup failure retried another endpoint"); }
                    catch (SocketTimeoutException expected) { check(true, "handshake rejection never retries/falls back"); }
                } catch (Exception e) { throw new RuntimeException(e); }
            });
            HlsControlProfileSmoke.Exchange e = start(null);
            new MiniClientServlet(local).doPost(e.request, e.response);
            String body = e.body.toString();
            check(e.status == 500 && body.contains("127.0.0.1:31099") && body.contains("graphics handshake")
                    && body.contains("IOException") && body.contains("reply 0"),
                    "servlet reaches loopback with broken advertised DNS and reports exact handshake failure");
            peer.get(5, TimeUnit.SECONDS);
        } finally { worker.shutdownNow(); }

        HlsControlProfileSmoke.Exchange dns = start("web170-unresolvable.invalid");
        new MiniClientServlet(explicit).doPost(dns.request, dns.response);
        check(dns.status == 500 && dns.body.toString().contains("UnknownHostException")
                && dns.body.toString().contains("web170-unresolvable.invalid:31099")
                && dns.body.toString().contains("media handshake") && explicit.clientCalls == 0,
                "explicit unresolved host reports endpoint/class/stage without local substitution");

        try (ServerSocket closed = new ServerSocket(0, 1, InetAddress.getByName("127.0.0.1"))) {
            String target = "127.0.0.1:" + closed.getLocalPort(); closed.close();
            HlsControlProfileSmoke.Exchange refused = start(target);
            new MiniClientServlet(explicit).doPost(refused.request, refused.response);
            check(refused.status == 500 && refused.body.toString().contains(target)
                    && refused.body.toString().contains("ConnectException"),
                    "explicit closed port retains distinct connection-refused diagnostics");
        }
        MiniClientSessionManager.stopAll();
        System.out.println("MiniClient endpoint regression: " + checks + " PASS (synthetic APIs/peer, real TCP and servlet)");
    }
    private static Socket acceptMediaThenGraphics(Socket media, ServerSocket listener) throws Exception {
        byte[] header = MiniClientRecoverySmoke.bytes(media.getInputStream(), 8);
        check(header[7] == 1, "default servlet opens media handshake first");
        media.getOutputStream().write(2); media.getOutputStream().flush();
        return listener.accept();
    }
}
