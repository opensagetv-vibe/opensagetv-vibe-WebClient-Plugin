# Optional continuous WebSocket media

WEB-135 adds **WebSocket / MPEG-TS (Fixed, Experimental)** to Transport settings.
It is a separate browser delivery method, not Android Push renamed and not HLS
over a socket. Existing Auto/HLS/native/MPEG-TS choices and saved defaults stay
unchanged. Save affects the next source; Apply uses the normal owned-position
and paused-intent guards.

The existing plugin-owned FFmpeg producer writes MPEG-TS. An authenticated,
same-origin socket tails that exact producer file; mpegts.js transmuxes those
bytes for the browser's MediaSource decoder. There is no additional encoder,
arbitrary TCP bridge, new server port, Core patch or normal-playback MCP
dependency. Stock Sage.jar, original FFmpeg and host Jetty remain untouched.

## Capability and fallback

The client probes `socket/capabilities` before starting. Unsupported browsers,
missing/failed servlet capability, or automatic bitrate adjustment select the
existing HLS route visibly when fallback is allowed. Strict no-fallback refuses
instead. Saved WebSocket selection is not overwritten by negotiation. A real
socket delivery failure after consumption uses existing source-owned HLS recovery.
WEB-137 first tries the same producer over ordinary HTTP when a socket
connect fails before any bytes in that connection, including lazy refill. Allowed
fallback uses a2s connection budget; strict mode retains8s and never changes
delivery. The public custom-loader contract delivers exact `bstart` bytes into
the same decoder/cache; no encoder, seek, caption epoch or MSE reset occurs.
After one cold failure, subsequent refills of that producer stay HTTP.
The HTTP response must independently witness the exact byte start. Strict,
stale, protocol/consumer and failures after consumption retain established
recovery. Diagnostics preserve requested WS and report actual HTTP and the
main-thread custom IO policy honestly, not a nonexistent worker switch.

This first WebSocket version is **fixed bitrate**. Shared MIM adaptation remains
qualified on HLS, not silently advertised on this transport. AirPlay/receiver,
physical iPhone and VPN acceptance require their own evidence. Host WebKit is
not an iPhone certificate or proof of a particular hardware decoder.

Use the same authenticated origin as the webpage, with WebSocket Upgrade
forwarding if a reverse proxy is present. HTTPS requires WSS. The Origin check
is exact scheme/host/port; do not disable it to conceal a misconfigured proxy.
No passwords or bearer credentials are inserted into media URLs or JavaScript.

## Bounds and ownership

- Subprotocol `vibe-ts-v1`, exact active random stream ID, same-origin and
  authenticated user required. Cross-origin, missing auth, unknown owner and
  incompatible subprotocol are refused before streaming.
- Binary chunks are at most32768bytes, with at most32 unacknowledged chunks
  (1MiB wire credit). Client controls are restricted to bounded `START` and
  aligned monotonic `ACK` offsets. This is a wire bound, not a claim that the
  entire browser or decoder uses only1MiB.
- One socket per stream, at most16 active writer tasks, no queued writer jobs;
  write/credit/idle waits are bounded. Stop/seek/page retirement cancel ownership
  and close the old socket. No stale callbacks can paint a replacement source.
- Lazy-loading resumes the same producer at its absolute byte offset, rather
  than replaying byte zero. Browsers still refill in bounded bursts, not a
  promise of constant network utilization. Pause must not become Play.
- Compression is disabled for already-compressed MPEG-TS. The public custom
  loader cannot cross mpegts.js' worker structured-clone boundary, so this
  optional mode uses main-thread IO/transmuxing, reported honestly in diagnostics.
  Ordinary HTTP MPEG-TS retains its existing worker configuration.

Capabilities also report active socket/writer counts for bounded cleanup
verification; no stream IDs, paths or credentials are returned there.

## Packaging and validation

Six pinned Jetty9.4.58 WebSocket/client libraries are local to this WAR. Host
server/HTTP/util/io/servlet libraries are compile-only, never installed over
stock Jetty. `prepare-websocket.py` removes only the automatic Servlet initializer
service entry; every upstream class/license byte is retained. Explicit servlet
registration and WAR-local API visibility avoid the initializer's isolation
failure. Plugin-local compression pools avoid the newer ensurePool API absent
from SageTV Jetty9.4.44. Package tests verify all of those byte/Java8 boundaries.

Run focused loader/playback/package/credit-window tests, negotiation/layout/PWA
tests, then `tests/installed-websocket.py --run-stock232`. It uses one disposable
exact UI and the canonical completed fixture; records actual delivery, first
frames, ordered seeks, reserve, byte resumes, captions, Pause/Play/tail and
independent teardown. `--disconnect --modes websocket` closes real browser
sockets and requires decoded HLS recovery, not a mocked callback. The test's
only installed-JS seam is a passive snapshot/log accessor; original asset hashes
are checked first. Test credentials come only from ignored configuration.

Playwright host WebKit needs explicit test-context Basic-auth headers for
WebSocket requests (its httpCredentials challenge path alone returned401);
Chromium's ordinary challenge path was also tested. This harness accommodation
is not a browser credential bypass or physical Safari qualification. See
https://github.com/microsoft/playwright/issues/10417 .

Current measured acceptance and limitations belong to
`artifacts/results/WEB-135/RESULT.md` and the affected WEB-137 result, not this
architecture description. WEB-136 owns repeated latency/alternative comparisons.
