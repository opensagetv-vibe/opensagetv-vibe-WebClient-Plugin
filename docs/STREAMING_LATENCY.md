# Shared streaming latency qualification

## Physical iPhone — December3 qualification

See [WEB-153 results](../../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-153/RESULT.md) for actual device
startup/replacement-picture timings at1000/4000/8000kbps, independently verified
encoder targets, Native versus MSE attribution and automatic ramp measurements.
The initial2000-ceiling comparison retained adjustment; it is not a fixed2000
encoder benchmark. HTTP-TS/WebSocket selections on this iPhone fell back to
HLS/MSE and must not be advertised as separate native TS/WS measurements.
In-buffer and encoder-replacement seek timings are separate. Observed frame
witnesses, server API acceptance and host >1s wall measurements use different
clocks; never merge them into a claimed first-photon time.

WEB-154 fixes a separate silent native buffered stall with bounded same-producer
client repair; it is not a startup optimization or a new encoder/transport.

WEB-149 applies per-producer backpressure to ordinary Web transcoded files,
analogous to stock Android Push capacity limits. It preserves hardware and
bitrate/quality, fills the configured reserve, then slows the file writer via
an auxiliary original-video copy pipe. This is not a second encoder, new
transport or presentation clock. Existing browser state feedback supplies the
target; Copy/DVD/pipe/concat keep established policies. Actual CPU and target
frame evidence belongs in results/WEB-149, not inherited Android certification.

WEB-136 and Android TRANSPORT-006 own the cross-client investigation. Keep a
separate disposition for each client; shared producer code does not turn a
host-browser test into Android or physical-iPhone evidence.

## Reproduce measurements

Use the unified development container and exact installed source/WAR. Run
`tests/benchmark-transports.py --run-stock232` with the pinned browser Python.
It serializes one disposable UI/producer, rotates HLS, continuous HTTP MPEG-TS
and WebSocket MPEG-TS ordering, and records three ordered seeks per row.
Do not run competing browser/media tests during the final timing comparison.
The generated MPEG-2/AC-3/CEA fixture, 2000kbps/480p/Auto GPU and 30s configured
reserve stay constant. Start/seek wall time includes the control round trip
and a >1s playback-progress witness; it is NOT a first-photon measurement.
The application's firstFrameMs is a separate observed-progress clock, not a
hardware decoder latency guarantee. Keep errors/fallbacks and slow outliers.

`tests/benchmark-framing.py --sample artifacts/active/WEB-136/<sample>.ts`
uses a bounded sample of that real encoded output. A loopback-only server
paces FFmpeg stream-copy into continuous TS or fragmented MP4, with native
and fetch/MSE consumers. No extra server encoder, tuning of Core, or network
credential in local browser URLs. Compare 100/250/500/1000ms fragments and
short/normal input probing; this isolates framing, not GPU/live/adaptation.
`tests/benchmark-segments.py --sample ...` measures paced HLS publication and
actual EXTINF/keyframe cadence rather than trusting the requested target.

Test controls run once in order while Playwright's event pump stays alive.
Close the owned browser before server retirement, otherwise production
auto-reconnect can create another UI. Never repeat Watch/Seek or an uncertain
Stop merely to get a quicker measurement. Inspect actual activity first.

## Findings and client disposition

| Finding | Web task / disposition | Android task / disposition |
|---|---|---|
| F01: decouple startup from large forward reserve | WEB-136: already one-segment Auto startup; TS bypasses segment gate. Preserve configured reserve. | TRANSPORT-006: already qualified by TRANSPORT-002/005; explicit responsive Push/HLS thresholds and completed-file burst, not smaller steady reserve. |
| F02: QSV needs real IDR publication boundaries | WEB-136: WEB-043 already uses QSV forced IDR for HLS. Stream-copy test requested0.5s still yields1.001s at existing GOP; no false half-second claim. | TRANSPORT-006: MIM responsive-HLS already scopes forced_idr to its negotiated actual QSV encoder. Other encoders/Copy keep established options. |
| F03: keep completed media buffered without delaying startup | WEB-136: existing same-producer lazy byte refill and HLS top-up, not live-edge chasing. | TRANSPORT-006: existing bounded completed-file initial burst + steady pacing and HLS refill. Never burst ahead of an active/unknown writer. |
| F04: avoid restarting an encoder for safe buffered forward seeks | WEB-136: not copied blindly. MiniClientMediaBridge.timelineSeek schedules the stock native seek and public reportPresented refuses pending seeks. Changing only video.currentTime cannot acknowledge that stock transaction or preserve its caption/source epoch. Keep the qualified owned-position route rather than invent a clock/ACK contract. | TRANSPORT-006: already implemented/Non-Pro-qualified in TRANSPORT-002, guarded actual HLS ranges; backward/far/live/bitmap paths retain native seek. |
| F05: continuous delivery avoids HLS publication wait | WEB-136: explicit experimental WS plus existing HTTP TS, measured separately with fallback visible. | TRANSPORT-006: continuous Transcoded Push already qualified in TRANSPORT-003/005 using stock socket/clock. Do not duplicate JS/MSE or rename Push as HLS. |
| F06: shorter probe / fragmented MP4 / buffer preset | WEB-136: short probing of already-encoded H264 gave only small component gains, not proof for original MPEG2/AC3; Lowdelay HLS did not consistently beat Auto. No default/probe/reserve change. | TRANSPORT-006: no new shared producer win was demonstrated. Preserve original-source probe safety and independently qualified startup/reserve; a browser-specific MSE fragment choice is not an Android encoder setting. |
| F07: MP4 initialization portability | WEB-136: external Chrome MSE append failure corrected by delaying moov until the first fragment;32 corrected two-engine cases pass.100ms fragments are similar to existing TS, not a proven production latency win. | TRANSPORT-006: existing native Android TS/HLS does not consume this browser-specific muxed-MSE initialization. No new transport/dependency is justified by this isolated result. |
| F08: avoid a new encode for a cold transport connection failure | WEB-137: before bytes in each IO connection, resume the same producer through authenticated HTTP with an exact byte-start witness. Later lazy refills retain the decoder/cache/caption clock and prefer HTTP for that producer. Requested/actual/main-thread IO remain distinct; strict, stale, protocol, consumer and consumed-connection loss retain established recovery. | TRANSPORT-006: native Android Push has no browser WS handshake/MSE loader; do not apply a browser2s deadline to stock TCP. Existing owned-source HLS loader repair and guarded fallback already supply the applicable ownership principle. No Android binary change is inferred from browser PASS. |
| F09: avoid a LAN-sized adaptive initial/seek target | WEB-138 / ADAPT-002: optional shared conservative startup and recent healthy same-source seek memory. Saved maximum remains the recovery ceiling; no bandwidth estimate, second browser controller or extra encoder. Controlled slow-link Chrome/WebKit results are separate from physical VPN/Safari. | TRANSPORT-010/014 now have actual Non-Pro HLS and continuous Push conservative startup, pressure-reduced seek retention, recovery and new-source reset. External bandwidth-shaped LAN is not physical VPN. Final007/008/009 is scoped complete on Non-Pro1213 with independent consumer/frame evidence; shared provider PASS alone is not consumer proof. |
| F10: reuse successful hardware capability for the connection | WEB-139: connection-scoped positive lease; settings/runtime/failure/disconnect invalidation, bounded unpublished cached-start retry. Bitrate-only adaptation retains it. Local regression and affected runtime qualification are separate. | TRANSPORT-011/MIM-CACHE-001 reuse native preflight identity/cache; classified device failure invalidates only its matching positive marker. Actual-C++ age/settings/bitrate/failure tests pass. No copied browser lease, induced physical GPU reset or blind replay of exposed Push/raw/DVD bytes. See native compact result for the bounded next-eligible-attempt boundary. |
| F11: retain real pressure between feedback ticks/refills | WEB-139 reports a short real underrun once; shared ADAPT-003 retains recent proven pressure through low segment refills. User floors, cooldowns, stale/Stop and healthy/isolated-stall negatives remain. | TRANSPORT-012 adds exact-owner native observed-underrun retention through one accepted feedback window, without another policy/timer. Non-Pro constrained-link HLS/Push down/up and safe seek gates pass independently. Final009/015 affected native tail/seek comparison is scoped complete, not inherited browser evidence. |

The compact result under `artifacts/results/WEB-136/RESULT.md` supplies final
distributions, failures, decisions and exact build. This document is method
and interpretation, not a substitute for successful gates. HLS remains the
default and adaptation path. WEB-136's optional-WS benchmark used fixed-rate;
later adaptation/consumer evidence retains its own scope. Native Safari,
physical iPhone, WAN, AirPlay and Windows stay separately qualified.

## Android017–027 review (WEB-142)

The2026-12-02 comparison ports mechanisms, not numeric promises between
different control/decoder clocks. `firstPictureWallMs` is a passive browser
video-frame callback after the ordered control and new producer attachment;
`startupWallMs`/seek `wallMs` also require more than one second of playback.
Keep both, including slow TCP-connect samples. Neither is physical HDMI latency.

| Android finding | Web disposition |
|---|---|
|017/020/022 caption renewal and handoff waits | Android's legacy listener/cooldown is not in the Web route. Browser uses its owned A53/CEA/Teletext/DVB branches; do not add that listener or copy its offsets. |
|017 obsolete native Push child teardown | Web already uses its bounded plugin-owned process API and retires old seek producers outside the media monitor. Never apply the abandoned stock-Push native flag to a different raw/caption process contract. |
|021 successful capability reuse | Connection-scoped Web lease and provider/native positive caches already retain matching successful capability; hardware settings/tool/failure/disconnect invalidation remains. WEB-142 additionally removes the standalone decoder probe AFTER the real full decode/VPP/encode probe succeeds. Failed/missing VPP still gets independent decode qualification. |
|018/023/025/026 persistent/keyframe/full-GPU experiments | External prototypes were not qualified for production. Do not ship an unqualified persistent worker or infer that a surviving PID preserves captions, A/V clocks or decoder custody. |
|024 positive picture/clock evidence | Add passive browser frame callbacks to the comparison, separately from API acceptance, legacy health timing and the >1s progress witness. |
|027 stock SIZE available/total metadata | Web does not run Android's750ms Pull/SMB growth classifier. It uses its existing authorized source/recording state. No browser wait exists to remove here. |
|008/009 selected audio | Retain WEB-140's one-selected-source encode/map and source/seek/rate reset checks. Android's Push PID versus Pull ordinal distinction must not be applied to browser output track indices. |

The deduplicated Web probe is not a missing Android implementation: native
`hardware_encode_preflight` already runs one identity-cached encoder test,
not Web's separate source-generation/decode/VPP sequence. Android021 and
MIM-CACHE-001 own its existing invalidation/qualified-runtime evidence.
Buffered browser targets still follow the stock-owned seek transaction (F04),
not an unacknowledged `video.currentTime` shortcut. Compare buffered targets
explicitly with `--buffered-seek`; do not present them as Android's qualified
decoder-local fast-forward path. The configured steady reserve is unchanged.

### Controlled remote retest

`installed-websocket.py --task WEB-142` retains startup/producer/network and
buffer-feedback phases, actual delivery, real underruns and a final stable
tail for the exact-origin2000/800kbps plus100ms application proxy. This is not
a physical VPN. `browser-stock-network-quality.py` with
`SAGETV_TEST_TASK=WEB-142 SAGETV_INPLACE_TEST=1` changes only owned HLS media
body delivery8000→500→8000kbps and measures three fresh encoded video segments
at each accepted automatic target, with the same PID/producer/GPU witness.
No target or buffer samples are injected. The observer uses asynchronous
browser fetch and finite upstream keep-alive so fresh test-side TCP connects
cannot suppress feedback or manufacture an encoder stall. Close the browser
before retiring its owned session to avoid legitimate automatic reconnect.

The nominal3000ms client feedback interval could arrive2999ms apart at the
provider and lose a policy sample. WEB-142 uses3500ms scheduling eligibility
inside the existing callback, not a new timer or client-side bitrate policy.
Native TRANSPORT-029 has its own consumer gate; browser evidence is not its
qualification. MIM's3000ms receipt minimum and decision cooldowns remain.
Use a finite initial sentinel so the first report is eligible; tests cover
the real reporter initialization as well as the shared helper.

ADAPT-005 also retains healthy-rate memory through a normal7527->6746ms
segment dip. Near-empty reserve, actual buffering and three repeated pressure
samples still invalidate it. The2Mbps trace must prove automatic1250kbps
recovery and that the next seek requests that confirmed rate, rather than
quietly falling back to the1000kbps startup seed. Clients do not fabricate
buffer health or override the provider's remembered rate.

## Browser start/seek phase review (WEB-144)

The2026-12-02 investigation adds20 successful host-engine startup rows and48
ordered seeks on the unchanged094153 Web runtime/current provider. Two baseline
rounds compare disposable continuous-TS load overlap, progressive HLS and
selected-library preloading. Seek median changes are only46–160ms; large startup
gains do not repeat consistently. Cold hardware misses cost2.15–3.52s in
successful rows and4.17s in a retained incomplete observer run. Do not remove
qualification or reduce forward reserve to hide that cost. Library warming
is49–136ms of separately recorded pre-Watch work, not free total-latency removal.

Android OPENURL/FLUSH starts after different work than a Web ordered control.
Passive same-browser start-event phases narrow that comparison without claiming
identical protocol boundaries or photon timing. Local buffered seek needs a
negotiated native-clock/frame/caption transaction; retained MSE decoder custody
needs separate discontinuity/source/audio gates. Neither is implemented here.
Browser loader flags are not missing native Android features; applicable shared
cache/seek work retains TRANSPORT-006/011/021/024 scope. No default, installation,
Pro, phone, adaptive/WAN or publication change. Full evidence/dispositions:
`artifacts/results/WEB-144/RESULT.md`, `COMPARISON.json`, `FINAL_STATE.json`.

## Startup preparation implementation (WEB-145)

The Web plugin prepares its source/hardware before delivering the browser's
videoStart event. Browser buffer or MSE tuning cannot remove that pre-event
work. The bounded correction therefore stays in the existing Web lifecycle and
its capability owner; it does not add a Core patch, private extender command,
required MCP dependency, second encoder or another bitrate controller.

| Cost reviewed | Current disposition |
|---|---|
| Matching positive hardware receipt after idle | No wall-time expiry. Keep executable/runtime/INI/device/settings identity, bounded storage, failure invalidation and one unpublished retry. Software/negative results retain bounded retry; never replay already-exposed continuous bytes. |
| QSV encoder initialization twice | A successful real decode/VPP/encode qualification already proves the encoder. Skip its redundant lavfi encode-only initialization; failed/missing VPP still requires the independent encoder/decoder fallback checks. Other vendor selection order is unchanged. |
| Selected JS library starts loading after preparation | An authorized source's videoPreparing hint starts only its selected local library during preparation. Native HLS skips MSE downloads; no idle GPU warming or two-library preload. |
| Full diagnostics at each startup poll | Authenticated view=startup returns actual producer publication fields only. Real installed response260bytes versus8139bytes for full status; no caption/diagnostic locks or per-request filesystem refresh. Ordinary full health resumes after attachment; older servers may ignore view and return their original full status. |
| Empty MSE before readiness | Trial withdrawn. It had a real host-WebKit zero-frame stall and no proven large startup benefit. Three disposable readiness-before-attachment repeats passed; this is a conservative non-adoption, not proof of the stall's exact cause. |
| Shorter reserve, source probing, altered GPU preference or first GOP | Unchanged. Completed-source metadata already has identity-safe caching. Unknown/growing sources still need correct metadata, and FFmpeg needs real independently decodable boundaries. Do not hide costs by shrinking reserve or changing the user's quality/encoder selection. |
| Buffered decoder-local seek | Separate WEB-146 work. Changing only currentTime cannot acknowledge the plugin/stock seek or reconstruct caption epochs. No new local-seek capability is advertised by WEB-145. |

Keep exact-build component and actual consumer results separate in
artifacts/results/WEB-145/. The artificial cache-age A/B uses isolated JVMs,
not live-class changes or a physical elapsed-time claim. It measures preparation,
not full playback. Cold cache/source costs and control-connect outliers remain
in the measured distributions. Host WebKit is not physical iPhone Safari;
the bounded aggregate-byte/latency proxy is not a physical cellular VPN.

## Guarded buffered seek (WEB-146)

Stock232 normal-manager182109/WAR670110c4 adds an optional transaction for the
browser timeline, not a bare currentTime shortcut. Exact source/seek/flush/
producer, a fresh actual frame, completed ordinary source, healthy local
decoder, known STV/browser captions-Off, no selected file subtitles and target
inside one buffered range are mandatory. Browser rechecks after acceptance;
only a real target frame completes it. Rejection/deadline replaces once.
Stop/source/Flush/newer request or caption change retires stale work. Old
clients/servers preserve ordinary playback; normal playback needs neither MCP
nor Client Extension. Existing stock event201 updates the real accepted clock.

Final host Chromium/WebKit eligible HLS targets present in27.8–46.4/44–81ms;
continuous HTTP TS122.9/76ms, with retained producer and public file-clock proof.
A genuine completed state response delayed4s cannot erase that actual-frame
witness or leave the spinner stuck; wrong ownership/missing completion cannot
confirm it. Public GetMediaTime is airing/epoch-relative for ordinary media;
the single-file fixture uses documented GetRawMediaTime, not a guessed offset.

Native STV, backward/live/DVD/unknown/out-of-buffer and active captions keep the
qualified replacement. Four actual stock/SageMC rows pass12 taps: native marker
119.2–1007ms, before new picture1149.1–2368ms. These are NOT decoder-local STV
taps or a new-producer decoder-reuse implementation. No new EOF/physical Safari
or universal low-latency claim. Keep source/control/browser phases, TCP outliers,
failed guard preconditions and observer corrections in artifacts/results/WEB-146/.
The earlier F04/WEB-142/144 entries describe their historical pre-contract state.

Final184701/WARbff57d0e adds optional per-UI monotonic request sequence. The
server refuses an older overlapping request that actually arrives after newer
acceptance; ignoring reordered responses alone is insufficient. Both engines/
HLS and HTTP TS pass12 completed seeks/four older requests refused and public
file clocks. Current eligible target frames51.4/50ms HLS,121.3/44ms TS. Prior
182109 native STV/delayed-ACK proof remains separately attributed. This bounded
browser/servlet ordering change reruns affected paths, not an unrelated matrix.

## Remote-first lifecycle boundary (WEB-138)

The browser's existing buffer reports cannot choose the initial producer rate:
stock MiniClient Open/Seek reaches the plugin's native stream factory before
first-frame buffer feedback exists. A browser-only pre-save would overwrite
the user's maximum, duplicate the MIM policy or race an ordered stock seek.
The bounded fix therefore stays in the existing Web lifecycle glue and adds
only an optional pure-Java MIM policy hook, not a new server playback API,
Core patch, native encoder or INI change. No MCP dependency is added to playback.

Reproduce with `tests/installed-websocket.py --run-stock232 --task WEB-138
--modes hls --benchmark --seek-path browser --adaptive --video-kbps 4000
--minimum-kbps 500 --remote-kbps 2000 --latency-ms 100`. Run baseline and
candidate serially with the same source/settings. `--settle-seconds 60
--expect-rate up --expect-seek-retained` checks actual automatic recovery
and a sufficiently healthy retained seek rate. The45-sample observation can
seek before the new rate has acquired three healthy samples; do not mislabel
that earlier seed reuse a failed cache. Without `--benchmark`,
the affected lifecycle gate also exercises captions, reserve, Pause/refill and
EOF. The exact-origin loopback proxy paces real aggregate media bytes and adds
per-request latency; it does not emulate every VPN, packet loss, TLS, cellular
handover or physical Safari decoder. Never relabel this as a real VPN test.

The proxy must stream partial event responses immediately and close its owned
long-poll sockets before the idle guard. Its four unit tests cover those
conditions, the media cap, exact-origin restriction and parsed HTTP CONNECT.
An invalid proxy run is failed evidence, not a client timing measurement.

FFmpeg documents keyframe-dependent HLS cuts and MP4 fragmentation separately:
[muxer documentation](https://ffmpeg.org/ffmpeg-formats.html).
Input analysis/probing and read-rate controls are distinct from encoder speed:
[FFmpeg options](https://ffmpeg.org/ffmpeg.html).
