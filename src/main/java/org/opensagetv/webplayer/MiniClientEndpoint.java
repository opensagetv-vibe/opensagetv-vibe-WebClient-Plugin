package org.opensagetv.webplayer;

import java.io.IOException;

/** Select a local endpoint only after the public API confirms a server JVM. */
final class MiniClientEndpoint {
    interface ServerApi {
        Object isClient() throws Exception;
        String serverAddress() throws Exception;
    }

    static final ServerApi SYSTEM = new ServerApi() {
        public Object isClient() throws Exception {
            return Class.forName("sage.SageTV").getMethod("api", String.class, Object[].class)
                    .invoke(null, "IsClient", new Object[0]);
        }
        public String serverAddress() throws Exception {
            return SageApiBridge.create().getServerAddress();
        }
    };

    static String resolve(String requested, ServerApi api) throws IOException {
        if (requested != null && !requested.trim().isEmpty()) return requested.trim();
        Object client = null;
        try { client = api.isClient(); }
        catch (Exception unavailable) { /* Retain advertised-address compatibility. */ }
        catch (LinkageError unavailable) { /* Older/standalone Jetty deployment. */ }
        // GetServerAddress returns a hostname, which need not resolve inside
        // Docker. Server-hosted Jetty shares SageTV's loopback namespace.
        if (Boolean.FALSE.equals(client)) return "127.0.0.1";
        try {
            String advertised = api.serverAddress();
            if (advertised != null && !advertised.trim().isEmpty()) return advertised.trim();
        } catch (Exception unavailable) {
            throw new IOException("Cannot determine SageTV MiniClient address; specify the server URL parameter", unavailable);
        } catch (LinkageError unavailable) {
            throw new IOException("Cannot determine SageTV MiniClient address; specify the server URL parameter", unavailable);
        }
        throw new IOException("SageTV MiniClient address is unavailable; specify the server URL parameter");
    }

    private MiniClientEndpoint() {}
}
