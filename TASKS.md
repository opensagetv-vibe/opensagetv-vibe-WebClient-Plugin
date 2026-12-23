# OpenSageTV Vibe Web Client Plugin — active task list

> **Pre-commit task maintenance:** Immediately before every repository commit, move
> completed `[x]` items out of active sections and into
> `## Checklist change ledger`. Preserve IDs, evidence, and context; never
> discard completion history. Active sections contain unchecked work only.

Last updated: 2026-12-23 UTC

## Web Client Escape key — issue #5

- [ ] **WEB-183 — reporter Guide retest of Escape/Options (issue #5).**
  WEB-182 corrected ordinary browser command routing in 3.4.6; WEB-185 also
  addresses an embedded-browser preload that prevents Escape's default
  action. After the 3.4.7 beta release, confirm that physical Escape opens
  the actual SageTV Guide options in VS Code as well as Brave, and that local
  controls/Backspace still behave as intended. Synthetic command assertions
  are not this field proof.

## Web Client RGB texture tint — issue #3

- [ ] **WEB-179 — verify the Vibe Home Screen icon on a physical iPhone.**
  The 3.4.5 package includes public artwork/manifest, page metadata, cache
  renewal and Chromium/WebKit icon-decoding checks. The previously installed
  development candidate on stock `.232` returned anonymous 200 for artwork
  and manifest while protected page/API remained 401. A fresh physical Safari
  Add to Home Screen preview after release is still needed; do not treat a
  synthetic browser check as that field proof.

- [ ] **WEB-181 — verify reported Light/Dark STV after the RGB blend fix.**
  Public 3.4.4's command 24 discarded blend RGB, leaving white glyph atlases
  white against the reporter's Light-mode panels. The 3.4.5 source correction
  multiplies source RGB while preserving source alpha, destination blend alpha,
  signed/copy geometry and bounded handle-aware tint-cache invalidation.
  Baseline failed its pixel oracle; Chromium and WebKit production-renderer
  fixtures pass dark/white/coloured/transparent/partial-alpha pixels,
  replacement/free/line-update and retained-surface resize. After release,
  obtain the reporter's actual prototype STV Light, Dark and SageTV screenshots
  for unfocused/focused labels, icons and guide cells; synthetic tests are not
  that field proof. No Core or STV asset change.

## Community discussion 368 — all-source black playback and setup wizard

- [ ] **WEB-175 — verify modern FFmpeg runtime and reporter playback.**
  The 2026-12-15 diagnostic ZIP shows the root `SageTVTranscoder` launcher
  delegating to stock FFmpeg: `Unrecognized option 'hide_banner'`, exit 1,
  zero input/output bytes and six browser recovery attempts. The broken pipe
  is secondary. Web-owned transcoding now tests the actual launcher and may
  select the plugin's `ffmpeg.real` directly when the launcher falls back;
  it never treats a present launcher as sufficient. Qualify the local build,
  installed stock-server playback, and the reporter's Unraid retest before
  closure. Verify the reporter's FFmpeg runtime/INI/launcher health through
  plugin diagnostics; do not infer GPU encoding from plugin installation.
  The final 3.4.3 candidate passes exact-artifact package checks, real
  stock `.232` plugin-manager installation and Chromium HLS start/seek;
  Windows Playwright WebKit has no usable HLS player and is not a Safari pass.
  Source `6b57ef0` passed CI; release v3.4.3 and official catalog refresh
  `20060c1` are public, with Community368 reply `20450002` requesting the
  outstanding reporter field retest.
- [ ] **WEB-176 — reporter Unraid retest of client-wizard correction.** The
  server-wizard origin is now identified: Web's server-hosted MiniClient used a
  same-address loopback socket, which stock SageTV classifies as a server UI.
  Both local sockets now source-bind `127.0.0.2` so stock UI/STV client-wizard
  branches apply; bind failure does not fall back to server mode. Real TCP
  endpoint/startup/auth/recovery checks passed. Installed development build
  `3.4.2.20261216.061937` passed fresh-context/accepted-socket and browser
  render checks on stock `.232`; protected stock files stayed unchanged. The
  final 3.4.3 candidate again passed the stock `.232` fresh-context/two-socket
  check with protected stock files unchanged. The reporter's Unraid
  installation and confirmation of its first-run wizard are still pending.
  Do not alter server properties or answer that wizard as a test
  shortcut; a server already disabled must be re-enabled in normal server setup.

## Community discussion 368 — media filenames

- [ ] **WEB-173 - reporter live-TV retest.**
  Exact raw-space/index33 failure and local correction are established. After
  qualified publication, reporter must confirm the affected NFL/live case;
  its thirty-second timing and GPU behavior are not inferred from source tests.

WEB-169 is scoped complete2026-12-09; see artifacts/results/WEB-169/RESULT.md
and parent STOCK-015 for exact acceptance, builds, final preservation and limits.

WEB-168 is scoped complete2026-12-08: see artifacts/results/WEB-168/RESULT.md
and parent STOCK-013 for installed builds, actual affected consumer/output
proof and final preservation. Explicit unsupported/unexplained observations
remain non-PASS; no other-card/platform, Pro or publication inference.

WEB-167 is scoped complete: Chromium/WebKit HLS same-encoder native output
rates, A/V/CC/out-of-buffer seek/pause/clearing and final restoration pass.
Cold discovery/provider failure is corrected, not relabeled fixed-fallback PASS.
See its ledger/result; no physical phone or universal driver/backend inference.

WEB-166 is scoped complete: Chromium/WebKit HLS actual in-place rates,
same producer/encoder, A/V/CC/seek/pause and final preservation pass. No phone
or newly advertised HTTP/WS native-AMF rate-control claim. See its ledger/result.

WEB-164 is scoped complete: native AMD first and separate WSL38 recorded/six
real growing browser rows, selected audio/CC/seek/pause/source/EOF/filter and
actual800kbps adaptation/recovery pass. Final213141Z stock/runtime/settings/
tuner/zero-owner proof verifies. Unsupported rate/driver paths and unclassified
older observations remain explicit. No phone or publication claim; see result.

WEB-163 is scoped complete; recorded/filter/audio/adaptive/protocol/EOF and
real growing-recording checks are retained in its ledger/results. Chromium
HTTP/HLS, native Windows Chrome158 WS and WebKit all three routes cross the
previous write head with actual QSV decode/filter/encode. Older unified
Chromium153 WS seek falls back to HTTP and remains a failed WS/environment
observation, not a fixed TCP cause or universal PASS. Final stock/setup/power/
owned-task/zero-owner restoration verifies. No phone, WSL or release inference.

WEB-159/160 requested Windows226 scopes are complete in their ledgers/results.
Existing field/native-phone/publication conditions below remain distinct.

## Current physical iPhone qualification

WEB-156 is scoped complete:54 strict selectable server-filter transport rows,
36 actual output pixel cases and independent BWDIF software/motion references.
CPU YADIF/BWDIF filtering is not GPU filtering; BWDIF's pathological ID-band
artifact and control-inclusive timing outliers remain documented. Parent
STOCK-009/Android TRANSPORT-032 physical gates remain open. See
artifacts/results/WEB-156/RESULT.md and shared Intel/NVIDIA timing report.

WEB-153 is now scoped complete: actual portrait ten-row gate011838Z passes
alongside the earlier startup/seek/rate/live/EOF/DVD/caption/landscape evidence.
Keyboard-first field tooling corrects unreliable pointer activation; production
Info correctly rejects the test-owned Stopped dialog. Child-source playback
and retained video search/view explain later test-only timeouts. No production
patch or claim about the uncaptured original Info response. Final exact saved
profiles/decoder/observers/stock20/zero encoders/keeper OFF verified again.
Subsequent focused cellular/VPN work passes actual HDMI seek/pause/resume/live
continuity; keeper OFF again. Historical pipe-origin/receiver rows stay separate.
See artifacts/results/WEB-153/RESULT.md and completion ledger. No publication.

## Shared buffer settings

WEB-158 is scoped complete: actual loaded/concurrent owners, measured rates,
delivery outage/reconnect/seek/CC and client-only loader fix pass. See ledger
and results; generated growing/HEVC evidence remains externally scoped.

WEB-157 is scoped complete: actual Chromium/WebKit HLS same-process NVENC
down/up measured output and continuity/seek pass. See its ledger/results.

WEB-152 is scoped complete on stock232065732/WAR93c85fc3 and shared provider
063925/JAR39f7299c. Chrome actually confirms seven automatic steps to8000;
WebKit confirms three past the old cap. Both retain actual clock/new frames,
GPU output, pause/resume/42s seek and saved ceilings. WebKit constrained bodies
reduce to750 then recover900. Results retain failed observer/extraction/startup
attempts and physical-phone/WAN limits; no universal smooth/instant-switch claim.

WEB-150 is scoped complete on the same065732 build: both-host defaults/saved
choices/P13/settings/PWA/package and actual30s HLS/continuous HTTP start/seek
gates pass. Android SETTINGS-006 independently qualifies its controls. Current
native browser reserve, provider and RAM limits remain; no physical-phone claim.

WEB-151 read-only historical adaptive-rate diagnosis: actual QSV3100kbps with
8000kbps ceiling reports `handoff-budget`. The shared controller permits only
two stream-switch changes (2000→2500→3100), not an inferred bandwidth failure.
No live producer, preference or adaptation algorithm changed by diagnosis.

## Current startup/seek implementation

WEB-149 is scoped complete on stock232201139/WAR1bd08fa5: ordinary file
transcodes fill reserve then apply per-producer pipe backpressure. Both host
engines/HLS-HTTP show21.73–28.54% encoder-core CPU after fill; seven primary
starts/20 labelled seeks, four EOF seeks and two outage rows pass. Captions-Off,
adaptive smoke, actual45.3ms retained buffered seek and final audits pass.
See artifacts/results/WEB-149/RESULT.md; no Android/Core/phone/publication change.

WEB-148 read-only CPU investigation is complete: observed Web HLS uses full
QSV video but encodes7.4x into files, FFmpeg145–165% of one-core CPU accounting.
Push backpressure versus unpaced Web read-ahead is the dominant identified
difference. No matched Android A/B or fix claimed; see
artifacts/results/WEB-148/CPU_INVESTIGATION.md for evidence and bounded-lead proposal.

WEB-147 is scoped complete: missing/reset defaults use continuous HTTP MPEG-TS,
saved choices are preserved, HLS adjustment/DVD/fallback stay qualified. Local
and actual host Chromium/WebKit default startup/six seeks pass on stock232
snapshot192939/WAR9522377b, with package/18served/20stock/final-idle audits.
See artifacts/results/WEB-147/RESULT.md; Android and physical Safari unchanged.

WEB-145/146 are scoped complete on stock232. Final184701/WARbff57d0e adds
optional monotonic request sequence and passes actual reordered HTTP delivery
in both engines/transports, twelve completed seeks/four old requests refused,
selected locals/package/PWA/stock/runtime/idle restoration. Prior182109
qualifies a completed ordinary forward browser seek already in its decoder
buffer, with exact source/clock/frame/caption custody. Native STV/backward/
live/DVD/unknown/out-of-buffer/active captions retain replacement, not guessed
clocks or a fake ACK. Both host engines/stock-SageMC controls and restoration
pass. See artifacts/results/WEB-146/RESULT.md; physical Safari remains separate.

WEB-144 is complete to investigation scope:20 successful serial Chromium/WebKit
startup rows/48 seeks compare installed baseline with disposable overlap,
progressive-HLS and selected-library preload trials. No reliable large startup
win or production-default change. Cold hardware costs, measurement boundaries,
modest seek differences and next methods are in artifacts/results/WEB-144/RESULT.md.

Current user priority2026-12-01: finish authorized Android/Non-Pro work and
shared Web parity, including selected-track-only audio encoding below.
WEB-121/123 below retain external prerequisites; WEB-127/153 are scoped complete.
Optional WP15-002 is now scoped complete in
the ledger, and the existing starred observations retain their disposition. Missing phone/receiver access
blocks its physical row only. Continue independent investigation/implementation
and affected gates; publication remains unauthorized. Do not reopen a star or
declare an old unexplained observation fixed solely to empty the list.
The current physical Safari LAN rows and focused subsequent cellular/VPN
playback/seek/continuity are qualified. Historical pipe origin and supported
casting-receiver evidence remain unavailable, not a desktop or short-run PASS.

PUBLISH-001 is complete to publication/submission scope. Related GitHub releases
are public with verified assets; SageTV catalog PR132 is merged and generated
catalog refreshcf367959 is published using the official generator.
Android issue4 has a release/retest reply and remains OPEN. See the ledger and
artifacts/results/PUBLISH-001/RESULT.md; no outstanding field gate is promoted.

## Settings and statistics parity

WEB-143 is scoped complete: recent ACT/weighted10s AVG/visible PEAK, truthful
HLS-byte/TS-recent-rate/native unknowns and compact fixed-width layout pass
units/eight layouts/six actual Chrome/WebKit HLS/HTTP/WS/seek/hide-show rows.
Normal-manager094153/WARf3c7857d/18served/20stock and restored opt-in/
engines/INI/idle audit pass. See artifacts/results/WEB-143/RESULT.md; no phone
or publication claim. Android DIAG-018 has its independent completed Non-Pro scope.

WEB-142 is scoped complete to installed host Chromium/WebKit latency and
controlled slow-link/actual encoded adaptation below. Native TRANSPORT-029 and
ADAPT-005 Non-Pro acceptance remain independent; no physical-Safari or release
claim. See artifacts/results/WEB-142/RESULT.md and the mechanism-by-mechanism
Android disposition in docs/STREAMING_LATENCY.md.

WEB-140 is ledger-complete to selected-audio implementation and installed
Chromium/WebKit HLS/WS scope. Existing Web routing already encodes one chosen
track; all16 actual output-count/selection/seek/quality stages pass. See
artifacts/results/WEB-140/RESULT.md. No Web runtime change or physical iPhone claim.

WEB-139 / ADAPT-003 and WEB-138 / ADAPT-002 are ledger-complete to their
recorded constrained host-browser scopes. See artifacts/results/WEB-139 for
connection caching, bounded retry, pressure recovery and the retained TCP/
non-repeatable DVD-clock observations. This is not all-network or all-DVD
certification. Android010/011/012 have their independent completed Non-Pro
scopes in the owning list, not inherited browser evidence.

WEB-134 compact independent statistics is ledger-complete; see
artifacts/results/WEB-134/RESULT.md. New optional transport below is independent
of its passing HLS/statistics scope.

WEB-135/136/137 are ledger-complete to their explicit host-browser development
scope. Repeated WS/HTTP TS/HLS, actual browser-timeline controls, native capability,
fMP4/probe/segment/buffer alternatives and forced same-producer HTTP refill pass
or have explicit measured non-adoption/host-limit dispositions. See compact
results/WEB-136 and WEB-137; F01-F08 remain separately reconciled with Android
TRANSPORT-006. HLS stays default/adaptive, WS fixed-rate experimental. No physical
iPhone/VPN/Windows, underlying network-root-cause or publication claim.

WEB-133 supersedes only WEB-132's navigation: six compact tabs, short labels,
no verbose static explanations or duplicated dropdown-value rows. Local and
installed stock232 desktop/phone-sized Chromium/WebKit checks pass; preferences
remain unchanged by navigation. See artifacts/results/WEB-133/RESULT.md.

WEB-132 is ledger-complete to the affected development scope. Six collapsible
headings, retained profile keys, independent statistics and completed-source
refill pass focused local and installed Chromium/WebKit gates on stock232.
See artifacts/results/WEB-132/RESULT.md; no physical iPhone/publication claim.

## Hardware encoder parity

WEB-131 is ledger-complete to its affected settings scope; see
artifacts/results/WEB-131/RESULT.md. Independent WEB-127 remains unchanged.


## Current buffer-driven adaptation — WEB-127

- **WEB-127 - Buffer-only automatic bitrate policy shared with Android HLS-005.**
  User selects shared MIM ADAPT-001 controller. Send Minimum/Maximum at start
  and buffer reports afterward; do not duplicate policy in JavaScript or use
  bandwidth estimates. Plain Fixed uses Maximum. Provider owns drain/rebuffer,
  recovery/cooldown and published-output checks. Preserve native Safari HLS, negotiated
  in-place/qualified handoff, pause/seek/Copy/DVD/EOF guards and saved opt-ins.
  Test exact negative and positive policies plus affected browser/native-HLS
  integration; no stock Core change or fabricated physical-phone claim.
  Current scoped results: both host engines pass real down/up, QSV same-process
  output measurement and all six negative rows; all four Non-Pro HLS delegates
  pass. Linux host-native stalls even without adaptation, so it is neither a
  Safari failure nor a substitute for actual native-Safari qualification.
  Native-Safari scope now qualified by WEB-153; see completion ledger and
  artifacts/results/WEB-127/AUTOMATIC_TEST.md. Historical limits remain.

WEB-128 diagnostic bars and WEB-129 STV-only entry points are ledger-complete
to the affected browser/package scope below; not a physical iPhone claim.

## Current desktop/mobile controls — WEB-125 / WEB-126

Both are ledger-complete. Normal-manager224732/WARc6b7808c is installed on
stock232; exact assets, affected local and installed Chromium/WebKit layout/
X-menu refresh pass. Mobile landscape follows the operator reference; desktop
Live is left of Skip back, portrait retained. No physical phone/publication
or playback-matrix claim; see artifacts/results/WEB-126/RESULT.md.

## Current Windows consumer qualification - MIM-WIN-001

MIM-WIN-001's Windows Web consumer is ledger-complete to its recorded scope.
Manager-installed WAR9c4cecb7 handles stock Windows backslash recording URLs.
Growing Chromium/Auto and WebKit/Software plus fresh WebKit/Auto pass decoded
continuity/seek/Pause/Play/Stop. The earlier raw-QSV device failure/WebKit media
inspection hang remains an unproven intermittent limitation, not a fixed bug.
Runtime RESULT/FINAL_STATE retain stock37/INI, restoration and Portmaster caveat.
No physical-iPhone, full hardware-decode, Windows in-place-rate or publication claim.

## Current optional encoder rate control — WEB-124

Available Linux/browser qualification is complete; WEB-124 is checked in the
ledger. See artifacts/results/WEB-124/RESULT.md and QUALIFICATION.json.
Publication, new physical iPhone/VPN and unrelated receiver/platform tasks
remain separately scoped; do not replay completed matrices.

- [ ] **WEB-177 — optional growing-source same-encoder bitrate control.**
  Implemented the one-use localhost media socket so FFmpeg stdin remains
  free for bounded rate commands; raw `pipe:0` and providers lacking the
  capability still fall back. Installed stock `.232` QSV Chrome growing-source
  playback/seek and same-PID high/low/recovery packet rates pass at
  2545/1935/2501 kb/s for 2500/2000/2500 requests. Full Web validation
  passes. The exact test recordings were stopped, opt-in restored false and
  stock hashes verified 20/20. Keep open only for physical caption/A/V and
  Safari qualification of this new path: the Windows desktop WebKit runner
  lacks an HLS player; `.185` AMD/Mesa cannot qualify runtime VAAPI revision0.
  Neither is a successful rate test or grounds to disable the QSV path.
  [Result](../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-177/RESULT.md).

WEB-120 live replay correction and Watch live are implemented and installed;
affected unit/browser/actual stock232 gates pass. Physical iPhone/VPN confirmation
of this new correction is not claimed; see the completion ledger/result.

Status legend: `[ ]` active/pending work; `[x]` completed in the ledger;
`[-]` explicitly removed by the user, not passed; `[*]` might be fixed and is
not repeatable on the current build. A star is not a proven fix or an active
retest requirement. Preserve the evidence and reopen only if it recurs.
User2026-11-20 stars the DVD chapter-start and Safari caption-tail observations,
including their linked parent rows. This disposition supersedes older dated
"still open" notes below; it does not rewrite their historical failure evidence.
P15's stock alternatives are qualified with one unavailable transformed-input
item, P16 qualified scope with starred observations, and
P17's scoped publication is complete; none is a blanket all-feature phase.

Final physical route2026-11-20: user confirms cellular/VPN. Actual HDMI/BLE
menu redraw/recording/fullscreen/seek/CEA/EOF/resume and authored DVD root/
Select/chapter output pass scoped WEB023/CELLULAR_VPN_2026-11-20.md. No Wi-Fi
inspector or synthetic activation claim. WEB023 is ledger-complete; original
WEB115/DVD and WP16-003 historical stalls are now starred, no all-fixed claim.

Current remaining-scope continuation2026-11-20: WEB020/021 inventory/portable
adaptation and WP16-002/006 supported-or-unavailable/bounded matrices move to
the completion ledger; FINAL_SCOPE_2026-11-20.md records exact acceptance and
limits. Fresh actual phone caption093330 PASS7 and chapters093448 PASS5,
profiles/observers restored; original203329/024848Z do not recur, not fixed.
Corrected test-only session observation to never click Exit;2guard tests pass.
Actual HDMI093949 shows idle SageMC main menu. Cellular/VPN requested LAST;
await route confirmation, not another LAN replay. No runtime/Core/publication.

Scope reduction2026-11-20 (explicit user request): remove the five requirements
listed in the missing-files/hardware response: original84256 full-input replay,
original3.2.4 WAR rollback, physical gamepad, receiver/acoustic measurement and
actual property-present VIDEO_CC_STATE peer. These are REMOVED_USER_REQUEST,
not PASS, and no longer block parent tasks or release qualification. Existing
implementation and dated evidence remain; no files/equipment need be supplied.
VPN/remote, unrelated unreproduced failures and publication hold are unchanged.

RESUMED2026-11-20 04:45Z: user reconnects phone and authorizes finishing all
remaining executable work without checkpoint stops. Actual encrypted BLE,
HDMI landscape852x393/SageMC and paired exact-page inspection verified; current
playback/SW116.1. Firmware keep-awake explicitly ON60s, no host renewal loop.
First read-only CAS preflight finds no stale __phoneExperience observer and
current profile differs from the old borrowed test profile (auto/STV, scrub
OFF/adaptationON). Do not overwrite user/current defaults to invent a historical
restoration receipt. New WEB105 run saves exact private originals before
borrowing and verifies current baseline restoration. VPN/remote LAST; no
publication, Core change or Windows wake authorized by this resumption.

Non-phone continuation2026-11-20 UTC: WEB103/104/106 and bounded WP11 scope
qualified; WEB097 startup/shutdown moves to ledger, exact missing original
tail remains WEB107. docs/parity/NON_PHONE_READINESS.md lists remaining phone,
source, equipment, capability and publication boundaries. No3h test, phone
input, Core change, restart or publication in this batch.

## Current video-only casting — WEB-123

- [ ] **WEB-123 - Cross-receiver video-only casting.** User requests Apple TV/
  AirPlay, Chromecast and Fire TV, keeping controls on the phone. Browser-only
  scope remains: implement the native AirPlay/Remote Playback picker without
  mirroring, new encoders, credential export or source replay. Actual receiver
  Browser picker implemented/installed032112; mock API DOM22 passes, not a
  physical receiver PASS. Qualification is separate. Google Web Sender does not support iOS, and
  Fire TV Matter Casting requires phone/receiver app integration; do not label
  these implemented merely because a Cast icon exists. A universal iPhone
  path needs a native/receiver or server-side casting bridge integration, not Core
  changes or disabling Web authentication. Record supported/unavailable states.
  Non-phone review2026-12-01: docs/VIDEO_CASTING.md records platform/API,
  authenticated-media and MSE-URL boundaries against primary vendor sources.
  Existing22 mocked-picker Chrome/WebKit assertions pass again. No new casting
  runtime defect was demonstrated; actual receiver qualification and any new
  native/receiver bridge are not a runnable desktop-only closure.

## Current buffering recovery — WEB-121

- [ ] **WEB-121 - Preserve server-side evidence of unrecovered live buffering.**
  Current2026-12-04: user resumes actual cellular/VPN after completed WEB-153
  LAN/portrait scope. Actual VPN HDMI fixture seek/pause/resume/fullscreen and
  isolated7.1 live output pass. Same QSV producer31 samples/150.047s advances
  browser148,692ms/input40,084,984→176,261,656bytes, no recoveries/errors;
  later20s observation and actual HDMI motion pass.10.11.0.2 exposes no paired
  inspector endpoint, no network changes. Exact source/UI/revision/freshness,
  signed source-ID and short-capture guards qualified;3+3+2 offline checks.
  Final stock20/zero encoders-recordings/idle phone/keeper OFF and tuner3 free.
  Saved settings unchanged; no forced-outage or adaptive VPN claim. Older pipe
  origin did not recur, so remains open for evidence rather than invented fix.
  See artifacts/results/WEB-121/CELLULAR_VPN_2026-12-04.md and final-state JSON.
  Current2026-12-01 non-phone follow-up: retained210919Z proves source EOF wait,
  not the precise pipe origin;223322Z lacks browser state/revision. Correct
  stale hard-coded feedback revision to the actual playback asset, enforce a
  source contract, and qualify an owned-browser HLS GET outage/recovery in
  Chrome/WebKit. These checks cannot retroactively prove the historical cause.
  Completed132025/WARc7aae17e: actual25s GET outage drains/refills on the SAME
  producer in both engines; final fresh-frame deltas332/273, observed WebKit
  counter reset handled honestly.111playback/7observer/26browser recovery/
  22cast/8PWA/full non-browser/package/served/stock20/final0 pass. Available
  non-phone engineering is complete; older pipe-origin/physical field evidence
  remains pending, not another executable desktop replay. See
  artifacts/results/WEB-121/NON_PHONE_2026-12-01.md.
  Latest2026-11-23: actual phone121.4 recurrence establishes a cross-server
  capture conflict:232 football5.1 and175 Marshals2.1 repeatedly take the same
  OpenDCT10703705-0. Source files stop; both servers log encoder-halt resets.
  Stock EOS/SeamToNext is working after physical advance; no browser cache or
  broken-pipe cause is established for this occurrence. With explicit user
  approval, stock Setup Video Sources moves232 to network tuner3 only using
  the sameFTA_60177 lineup; tuner0 is unconfigured on232. Readback confirms
  175 still uses0/1/2 and has provider0 on3; no175 writes/restart. Stock20
  verify, SageMC restored. Actual phone dfaa40d passes150.06s/11samples:
  input34,243,372 to197,934,860bytes, clock93,685 to244,382ms, positive reserve,
  zero recoveries/errors; tuner0/2.1 and3/5.1 remain separate. Seven synthetic
  observer guards pass. Current collision correction is qualified; keep older
  pipe-origin qualification separate. See TUNER_COLLISION_2026-11-23.md.
  User2026-11-22 reports iPhone playback works for minutes then drains and never
  recovers; session closed before a producer snapshot could be recovered.
  Add passive bounded input/encoder/HLS/delivery/browser history surviving
  session cleanup, automatic rotating server journal and normal report export.
  Verify stalled/growing/completed/paused/stale-owner and storage bounds;
  install through normal manager on stock232, verify loaded diagnostics and
  affected actual playback. Diagnose the original failure from captured evidence;
  instrumentation acceptance is not a proven buffering fix. No Core changes.
  Implemented/installed normal-manager3.3.0.20261122.205427, WARc077d273.
  Three reproduced defects corrected: native-loader no-recovery branch (same
  producer/actual-position repair); clean physical-piece EOF retry loop against
  longer wall duration; cold decoder replacement at a proven empty live tail.
  Final focused health27/support22/live49/EOF33/seek26/core33/playback104 and
  actual installed stock232/Chromium five rows pass, including zero recovery
  requests during piece0→1,77new frames, Watch live→piece28, input-gap wait and
  resumed210frames after one accepted recovery when source state changed.
  Real source gap is independently verified, not diagnosed as a VPN fault.
  Retained journal/normal ZIP3hash entries and stock20 verify. Final activity
  1795381225970: recording0/UI0/client0/no encoders. No restart/publication.
  Recurrence captured210919Z:99524 piece0 stopped growing at65434528bytes,
  browser71585ms; replacement fell through3attempts without attachment. The
  precise reported broken-pipe origin remains unproven. Do not blame a stale
  page solely from absent new telemetry; user reloaded after the incident.
  Additional213113/WARc94792a4 fixes source-owned HTTP recovery blocking native
  clock replies, duplicate replacements and missing/zero-byte HLS entries
  suppressing startup fallback. Clean, metadata-qualified completed empty
  seeks can return decoder EOF; nonzero exits/input errors cannot. New loaded
  browser revision and separate native/input error categories persist safely.
  Health32/support22/empty17/live49/EOF33/seek41/core33/playback105, CPU empty
  seek/preroll, HLS10/DVD6 and synthetic Chromium/WebKit DOM24 pass. Installed
  Chromium99524 PASS5: zero tail recovery submissions,91new piece1frames,
  explicit recovery acceptance10ms then91new frames;45s/20progressing pairs.
  WebKit213427Z/214148Z negotiated TS, not HLS: the harness incorrectly used
  container instead of player. Corrected gate asserts HLS. Preserve the TS
  empty-tail retry observation; it is not a claimed HLS regression/cure.
  Latest213922/WAR8289b240 adds explicit producerPreparing with a synthetic
  competing-retry guard, not proof of TS cause; playback106 passes. Final rows
  are in RESULT.
  Final explicit HLS on213922: actual WebKit214432Z and Chromium214554Z PASS5
  each, zero automatic tail recoveries,12ms explicit recovery acceptance,
  respectively91/90new recovery frames and9progressing pairs/20s each.
  Loaded121.4/15served assets/exact WAR/stock20/persistent report hashes verify;
  final1795384032402 recording0/UI0/client0/no encoders. Reviewed redundant raw
  retired recoverably; original phone and minimum TS evidence retained.
  New recurrence223322Z:99646 encoder79.752s/browser39.674s, then missing
  feedback; recorded source quiet, no native/input failure. Phone revision
  remains unknown; current223457Z/223648Z99647 session later advanced170.974s,
  not a cure. No observed phone asset GETs in bounded access-log window.
  Installed223956/WARf1c2ec79 corrects update delivery: distinct same-origin
  Reload navigation preserving settings/query/hash; mutable-shell revalidation
  and SW network cache bypass. Shell policy15 (failed-before), both-engine
  reload2/PWA8 and playback106 pass;72assets/223classes/15served/actual response
  headers/stock20 verified. This does not prove cache was the failure cause.
  Fresh phone121.4 on223956 is now verified; latest capture establishes and
  corrects the tuner collision described above. Remaining: qualify any separate
  original pipe recurrence with exact loaded state, not another identical matrix. Keep
  this incident open; the control-lock fix is not proof of its pipe origin.
  Evidence artifacts/results/WEB-121/RESULT.md; source-gap raw retained.

## Current mobile/Vibe modernization — starred observations

- [*] **WEB-115 - Reproduce and correct DVD chapter replacement startup.**
  **Status:** POSSIBLY_FIXED_NOT_REPEATABLE. Might be fixed indirectly; no
  recurrence on the current build. Parked by user request, not a proven fix
  or a reason to repeat successful matrices. Reopen if comparable failure recurs.
  Original investigation scope:024848Z failure under WEB014/WP16-004, beyond WEB114's
  completed single-transition diagnostics work. Exercise bounded next/previous
  chapter source replacements on actual stock232/SageMC/WebKit with QSV;
  capture real buffered ranges, media events, public producer/browser state
  and bounded existing MCP thread snapshot before cleanup. Separate browser
  attachment, producer and fixture failures using evidence; implement a safe
  client-first correction only after establishing the failure mechanism.
  Current available repeats:8 ordinary,8 synthetic150ms and8 synthetic500ms
  QSV replacements plus4 libx264 replacements pass; no root-cause/fix claim.
  WEB116 evidence installed035714/both-engine normal exports pass. Reader
  chapter/cached first clock are not displayed-position oracles. Comparable
  recurrence with improved observations is needed; no repeated identical soak
  or speculative recovery. Compact artifacts/results/WEB-115/RESULT.md;
  preserve original024848Z JSON/PNG. Starred disposition is not a verified fix.
  No phone, Core patch, arbitrary server API, ordered-command replay or soak.

Current2026-11-19:096 native first-picture same-producer compatibility is
installed via normal manager073911/WAR2e85e0, unit87/clean189input and affected
host/phone/PAL/cleanup pass.095service-retirement and WP03available-source
acceptance remain qualified in the ledger. Actual two-client isolation4rows
passes OWN-01. User has approved short test-recording creation/removal and
now prioritizes ALL available physical iPhone rows before desktop-only work.
Future Record/status/cancel passes both host engines; phone growth/completion
is next. Full-service/equipment/rollback/publication boundaries remain explicit.
Minimum old132824Off and074835HTTPtimeout are not claimed cured by later passes.
WP16-002 now has actual cold/warm HLS/MSE and TS/MSE on both engines and real
Chromium hidden/restore. Linux WebKit has no native-HLS MIME support and forced
visibility is not background proof. Compact WP16-002RESULT keeps those limits.
User made cellular/VPN ready LAST; real HDMI/BLE native-menu and playback
checks pass scoped WEB037 criteria and move to the ledger. Missing equipment/
source, optional Core and publication approval stay distinct, never presumed PASS.

WEB-087 is ledger-complete: installed145838/web087.1, actual iPhone two4row
passes including tiny native-menu fallback/new feature/new root/Stop restoration,
and actual host WebKit/Chrome4rows each. Continue remaining P08 teardown and
other independent unchecked scope; no all-disc/physical-finger blanket claim.

Current dependency2026-11-18: WP08-006's new exact one-picture fixture78957
finds Linux MIM dropping raw stdin tail on POLLIN|POLLHUP. Real FFmpeg decodes
one frame; MIM only sees NAV. Synthetic1025→1024 proves cause,6count/hash
cases pass after source correction. Required owning runtime MIM-STDIN-001 and
FFmpeg plugin0.1.25/MIM0.4.13 update uses normal manager, unchanged engines/
INI/Core; actual still and affected caption/Fixed/teardown gates follow.
This does not reopen unrelated completed clock/audio/menu/speed matrices.

Current13:15Z: normal manager FFmpeg0.1.25/MIM0.4.13 installed, guarded restart
13:09:31Z after independent0recording/UI/client proof. Wrapper/JAR match local
packages;20stock/INI/engines unchanged. Actual phone now gets1HLS segment and
2104highlight pixels, but native Safari errors4 before segment request.
Exact playlist declares TARGETDURATION:0 / EXTINF0.041711. A serving-only
minimum target1 candidate preserves actual EXTINF/segment/EOS; no fabricated
frame/clock or Core change. Local/normal-manager/physical qualification follows.

WEB-074 implementation/available-host acceptance is complete in the ledger.
Actual iPhone content-browser scope passes040014Z via trusted ESP32 clicks;
physical portrait393x793 and user rotation852x393 are observed040224Z. Broader
phone acceptance remains WEB-023, not a host-WebKit/finger/audio claim. Current
normal manager042325/main080.1/mobile079.3/playback-SW081.2 includes the qualified
completed-recording/native reserve fixes.081actual recording ended/DVD decoder
return/Copy affected gates pass; compact081RESULT owns scope. Broader023 still
owns moving-video physical rotation/finger/WAN/acoustic/controller acceptance.
Its SageMC DVD list-Play/fullscreen navigation is not certified by direct
decoder-test Select: preview-context attempts stayed preview; keep unique
043152Z DVD report and043549/043708/043900Z layout reads for that follow-up.

WEB-073's identified Copy initial-reserve deadlock is qualified in the ledger.
Earlier unclassified162407/220422/224028 traces remain under broaderWEB-020;
do not claim every historical intermittent freeze had the same cause.

Historical checkpoint2026-11-17 21:14Z (superseded by current results above):
user reconnects phone and requests all remaining
authorized work/testing. Prior portrait-only pause is superseded. Verify074
on the actual phone, then continue072/073 and other executable acceptance.
Wi-Fi was initially disabled; user restored it21:24Z. Paired tunnel/RSD now
pass; ESP32 Home/Search opened SageTV Vibe to its server sign-in dialog.
No pairing reset/firmware flash/code submission. One bounded test keeper runs;
motion receipts are not a no-lock PASS. Stock232 caption comparison continues
serially; traced CEA now has visible STV text, awaiting no-trace comparison.
Copy rerun212516Z fails exact replacement-origin verification after Teletext
seek; cleanup succeeds. Keep this separate from the prior DVB frame freeze.


RESUMED2026-11-16: user explicitly requests full Web Client phone/HDMI tests
through ESP32MCP and required bridge fixes. Bridge011operator acceptance passes;
actual read-only37.6s session renewal/no idle reports. Resume023/049/022/014
available physical rows, not only an isolated provider gate. Real BLE input and
paired exact-page observations must remain distinct from synthetic DOM/finger/
native OS proof. Keep settings/stock files and unrelated clients protected.

Current acceptance order (user2026-11-15):050..055 implementation and affected
host-browser batch COMPLETE. Final manager042532/web055.5 passes actual17-row
DVD acceptance in Chrome/WebKit, including settled subtitle-after-seek timing,
Off, bookmark restoration and native fallback. Measured automatic down/up and
six negative profiles, source previews and both native STV timelines retain
their separate results; no unrelated completed matrix replay. Shared Android
003/005 available Linux scope and MCP20 bookmark safety are complete.
Current follow-up: user reports the WEB-037 home-Wi-Fi SageMC highlight redraw
issue looks fixed after the second update. This scoped acceptance is in the
ledger; continue049/023, with037 cellular/VPN acceptance still separate. Historical full-parity,
warm-caption and all-disc work below is NOT silently closed by this batch.
Host browser evidence is not a physical Safari,
touch, audible-sync, cellular/VPN or AirPlay/HDMI acceptance claim. Current
source-preview browser qualification is recorded in compact
results/WEB-053/BROWSER_ACCEPTANCE.md. Physical acceptance instructions are
docs/IPHONE_HDMI_ACCEPTANCE.md. Do not replay unrelated historical matrices.



WEB-018 and WEB-019 implementation/available-browser/stock232 gates are in the
checklist change ledger. Physical iPhone acceptance is WEB-023, not a claimed
pass from emulation. Current development installation is3.3.0; not published.

These tasks refine WP13/WP14 and retain their unrelated field gates. Current
stock232 Core/native/original FFmpeg remain protected. Android is a reference,
not a repository to modify for this Web Client request.

WEB-020/021 inventory/portable adaptation are now ledger-complete within the
reviewed stock HTML5 scope. See docs/parity/FINAL_SCOPE_2026-11-20.md. This
does not close the separate WEB115/DVD or WP16-003 historical failure cases.

### Historical WEB-023 acceptance notes (current completion is in the ledger)

Original scope: On an actual
  iPhone, verify Safari login, Add to Home Screen/standalone launch, portrait/
  landscape controls, Native HLS audio, user-gesture playback, calibration,
  background/return and supported HTTPS-only APIs. Physical gamepad and
  receiver/acoustic acceptance are removed by user request2026-11-20, not PASS.
  Chromium/WebKit
  emulation and synthetic input are not these physical passes. Windows/browser
  platform rows remain separate; do not wake Windows185 for this Linux scope.
  **2026-11-12 access checkpoint:** ESP32-IOS-Bridge BRIDGE-001 establishes
  actual iPhone Safari inspection/control via `.113`/COM7 with37 live checks
  (21 MCP,7 dashboard,9 synthetic app menu/reload) and real WebKit screenshot
  inspection. No active app video source; no trusted gesture/audio/PWA/gamepad
  pass. Owning bridge TASK.MD/WORKFLOW.md track BRIDGE-002 for actual app
  defect/package-deploy acceptance. All phone interaction uses this bridge,
  not a direct phone-PC cable. WEB-023 remains unchecked.
  **2026-11-16 actual phone:** landscape32controls/two gear columns/44px,
  neutral Settings focus/keyboard/source preservation, native HLS/standalone,
  CEA startup/30s seek/upward fixed-width text and paused hold, paused full-QSV
 700→1000kbps Apply/exact saved profile restoration pass. Native iOS diagnostics
  ZIP preview shows7KB; Save to Files/dismissal needs user OS interaction.
  Warm captions after quality, portrait/rotation, stock timeline, calibration,
  DVD/recovery remain. HTTP secure APIs and absent gamepad honestly unavailable;
  no WAN/audio claim. Compact results/WEB-023/IPHONE_ACCEPTANCE.md.
  **Actual ESP32 continuation2026-11-17:** Home Search/Enter launches the saved
  standalone app. Real trusted BLE canvas long press/gear/Video-Audio-CC Back,
  neutral focus and Safari Play video pass; no synthetic click claims. Actual
  STV-authority CEA after30s seek:60/60samples/fixed-width/upward text. Paused
 1000→700→1000full-QSV Apply/exact saved restoration and warm captions pass.
  Real BLE calibration Play/Back and assigned-source retirement/paused ready0/
  offset0/exact profiles pass; HDMI audio measured separately, not acoustic
  certification. Native select key receipts alone did not apply a caption
  setting; its temporary UNSAVED form was restored without a persisted change.
  Remaining physical timeline/rotation/DVD/recovery/Files and distinct absent
  gamepad/HTTP-secure/WAN scopes are not auto-closed by these results.
  **0855..0911Z continuation:** native Share/Save to Files/dismissal, actual
  short Home/background/return with moving video, longer-expiry automatic
  reconnect and actual portrait393x85232controls/44px/two columns pass. Both
  native timeline markers and authored DVD/native+optional EOF now have their
  own completed ledgers. Original bookmark absence/browser profiles/public
  companion settings/hook and temporary OS orientation-lock OFF are restored.
  Compact IPHONE_FILES.md/IPHONE_LIFECYCLE_LAYOUT.md retain exact boundaries.
  New landscape sensor rotation, absent gamepad/HTTP-secure/WAN/acoustic rows
  remain distinct; these combined requirements keep parent023 unchecked.
  **2026-11-20 resumed phone:** normal manager053814/main117.2 actual native
  DVD search/Apply/normal ZIP qualify scoped WEB117/RESULT.md. Real input055426
  PASS5 verifies special-key harmless mapping/none/local printable+Backspace/
  pointer/63.8s firmware idle delivery; exact raw profiles/draft/observers
  restore. Actual native caption-tail055627 PASS7/EOF clear/reconnect/reopen
  and four DVD chapter replacements055808 PASS5/presentation~1x pass; original
  intermittent203329/024848Z causes remain unproven, not declared fixed.
  Compact WEB023/IPHONE_2026-11-20.md. No unrelated matrices or3h soak.


- [*] WEB-014 Verify applicable authored-DVD startup, menu, SPU, navigation,
  title/chapter/audio/subtitle, fallback, and teardown gates on `.232`.
  **Status:** POSSIBLY_FIXED_NOT_REPEATABLE. Applicable scoped gates pass;
  remaining chapter-start observation is the same starred WEB115 case, not a
  separate active failure or all-disc certification. Reopen only on recurrence.
  The exact-path authored Vibe fixture now starts hardware HLS, advances video,
  shows the menu background and 4,716-pixel SPU highlight, opens Languages,
  processes DVD Return/DVD Menu, and repeats root-to-submenu navigation without
  a browser error. Generated forced hardware failures also reach playable
  software fallback after input EOS. Title/chapter/audio/subtitle selection,
  Stop/replay now pass9actual iPhone rows101110Z on WEB-063 manager094759:
  English/Spanish, actual SPU/Spanish retained after chapter, English restore,
  title2 and Stop/replay. Fresh Audio Change101818Z issues stock FLUSH and new
  bd81consumer; HDMI439.967Hz confirms Spanish (not a no-FLUSH claim).
  PAL/sparse/ALADDIN clocks/frames/Stop pass101338Z. PAL root is720x576/
  4716pixels; ALADDIN has no authored menu-video VOBs (command-only VMGM
  table remains), root correctly returns feature. Profiles unchanged.
  WEB110 now establishes the pinned stock9.2.17 native angle handler is an
  empty false-returning operation (verified JAR bytes), and current WebKit
  reproduces unchanged angle1 while video advances. Existing optional navigator
  passes actual1/2/3/1 pictures on the same installed build. Native-only angle
  switching is unavailable without that optional owner; no Core patch or
  automatic hook. Historical102555 picture timeout is not universally attributed
  to this finding. Evidence: artifacts/results/WEB-110/RESULT.md. Navigation
  is public MCP setup, not BLE proof; HDMI tones are not acoustic/lip sync.
  Complete remaining angle/long-run applicable gates and keep full-matrix
  claims scoped to actual evidence, not every authored DVD layout.
  **2026-11-20:** WEB113 search implementation/installed stock+SageMC four-row
  acceptance completes its scope. Unique024848Z WebKit next-chapter startup
  stall occurred before search (0.121s/new source/no frame advancement), then
  did not reproduce on025155Z. Preserve active WEB113 failure JSON/PNG;
  enhanced public-producer/browser diagnostic capture is ready. This is not
  proven fixed or attributed to Time Scroll by a later PASS.
  WEB114 bounded investigation now completed: isolated actual matched QSV
  WebKit/Chromium chapter transitions sustain pictures; real diagnostic export
  self-test validates pre-Stop capture. Four later WebKit transitions do not
  reproduce the original; safe production correction still needs a recurrence
  with the missing producer/decoder evidence. Owning WEB114/RESULT.md.
## Imported historical task ledger

# v3.2.29 field fix — DVD menu retained frame

# SageTV Web Player — Android parity task master

**Revision 11 — 2026-09-25 · Runtime 3.2.12-P09 · DVD SPU decode/highlight/browser overlay and native-key navigation integration implemented locally; authored real-disc acceptance remains field-open**

This is the authoritative checklist for this WebPlayer project. It does not replace the Android repository TASKS.md. The user requested all task phases in the project ZIP **before implementation starts**. P01 now contains the completed frozen-source intake, executed baseline tests, fixture/tooling work, live server identity record, and saved audit ledger. Real pinned vendor MSE playback remains an explicit external acceptance row. P02 runtime architecture is retained. P03 implements local DVB Teletext subtitle decoding/presentation, P04 implements DVB bitmap decoding/presentation, P06 implements ordinary text/PGS/DVD-subtitle presentation, and P07 implements the native DVD wire/input session while leaving visible DVD A/V to P08.

Reference: `opensagetv-vibe/opensagetv-vibe-android-client` at commit `f1ba340e05fe18eaaba939253a933c3dfe6d6caf` (v0.5.95 checkpoint, source/dev). The actual Git tree is `06a4c99958b8e07f6ad84b0c0d721a7b92e71918`.

Canonical progress2026-11-20: **120/127 WP tasks complete in stated scopes,
3removed,2starred observations,2pending** (unavailable transformed input and
publication hold). Counts come
from current checkboxes, not the obsolete P08-era58/127 summary. P00 6/6,
P01 8/8,P02 8/8,P03 8/8,P04 7/7,P05 6/7,P06 6/6,P07 8/8,P08 8/8,
P09 7/7,P10 7/7,P11 8/8,P12 6/7(one removed),P13 7/7,P14 7/7,P15 4/5(stock alternatives),
P16 5/7(two stars),P17 4/6(one removed/one publication hold); P05's seventh row is also removed, not open.
Available stock/DVD/GPU evidence is now real and dated;
Peer/receiver/original-WAR rows were removed by user request, not certified.
Broader final matrices and separately approved publication remain distinct.
WEB102 qualifies isolated real disk pressure.
User removed3h elapsed testing; no long run is required or running. WEB106
qualifies short coexistence and WP11-008 closes bounded changeover below.

## Status and history rules

- `[x]` means the stated acceptance criteria are satisfied with linked evidence. Source-code existence or an upstream Android checkbox is not browser acceptance.
- `[-]` in the ledger means REMOVED_USER_REQUEST, not PASS or pending work.
- The2026-11-20 scope reduction supersedes older dated missing-file/equipment
  dependencies below; retain those historical observations without re-adding
  their waived tests to active parent matrices.
- Keep permanent IDs and completed entries under `## Checklist change ledger`.
  New findings get new IDs. Reopening/reordering records the reason and
  revision; never rebuild the list from chat.
- An implemented item awaiting field proof remains unchecked with an explicit `IMPLEMENTED_AWAITING_FIELD` note. Missing hardware/fixtures/permissions are `BLOCKED` or `UNTESTED`, never PASS.
- For each implementation change update this file, `docs/parity/TASK_INDEX.json`, matrix rows, evidence and the ledger together. Preserve user settings and the stock Sage.jar boundary.
- The2026-11-20 request authorizes P15 stock-compatible alternatives. It does
  not authorize Core patches, remote publication, database mutation, privileged
  mounts or unrelated share writes. Historical planning alone grants none.

## Phase order

| Phase | Deliverable | Dependencies | State |
|---|---|---|---|
| P00 | Preserve the working build and publish the plan | None | COMPLETE_PLANNING_ONLY |
| P01 | Complete the upstream fix ledger and regression baseline | P00 | COMPLETE_CANONICAL_SCOPE |
| P02 | Shared playback, track and subtitle architecture | P01 | COMPLETE_CANONICAL_SCOPE |
| P03 | DVB Teletext subtitle decoding and continuous presentation | P02 | COMPLETE_CANONICAL_SCOPE |
| P04 | DVB bitmap subtitles | P02 | COMPLETE_CANONICAL_SCOPE |
| P05 | Stock SageTV CC authority and virtual CC1/CC2 | P03, P04 | CLOSED_WITH_USER_WAIVERS |
| P06 | Ordinary text, PGS and VobSub/file subtitles | P02 | COMPLETE_CANONICAL_SCOPE |
| P07 | Native DVD protocol and pushed-media session | P02 | COMPLETE_CANONICAL_SCOPE |
| P08 | DVD MPEG-PS A/V conversion, timing and still menus | P07 | COMPLETE_LOCAL_RUNTIME |
| P09 | DVD SPU subtitles, highlights and interactive navigation | P08 | COMPLETE_CANONICAL_SCOPE |
| P10 | Disc sources, title selection and library metadata | P08, P09 | COMPLETE_CANONICAL_SCOPE |
| P11 | Seek, Comskip, growing files and sustained buffering | P02 | COMPLETE_CANONICAL_SCOPE |
| P12 | Audio, playback controls and quality-policy parity | P02, P11 | CLOSED_WITH_USER_WAIVERS |
| P13 | Remaining GFX, input, lifecycle and optional unified surfaces | P02 | QUALIFIED_AVAILABLE_STOCK_LINUX_SCOPE |
| P14 | Diagnostics, configuration profiles and server-share workflows | P02 | COMPLETE_CANONICAL_SCOPE |
| P15 | Optional extended-Core/provider integration | P07, P08, P10 | FOUR_STOCK_ALTERNATIVES / TRANSFORMED_INPUT_UNAVAILABLE |
| P16 | End-to-end parity acceptance matrix | P03, P04, P05, P06, P09, P10, P11, P12, P13, P14 | QUALIFIED_SCOPE_WITH_FLAGGED_OBSERVATIONS |
| P17 | Release, manifests and future parity maintenance | P01, P16 | AWAITING_PUBLICATION_APPROVAL |

Caption and DVD lanes can progress in parallel after P02. P05 integrates completed P03/P04. P09 depends on real DVD A/V from P08; it cannot be closed by protocol-only tests. P15 is optional and is not a dependency of P16/P17.

## Detailed tasks

## P00 — Preserve the working build and publish the plan

Capture the exact supplied 3.2.4 package and create a durable, source-grounded backlog before runtime implementation.

**Dependencies:** None. **Scope:** required.
**References:** U01, U02, U03, B01 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `README.md`, `handoff.md`, `CHANGELOG.md`, `PROJECT_MANIFEST.sha256`.

## P01 — Complete the upstream fix ledger and regression baseline

Turn “all fixes” into an auditable inventory and reproduce the working browser baseline before changing it.

**Dependencies:** P00. **Scope:** required.
**References:** U01, U02, U03, U15, B01 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `docs/PYTHON_PORT_AUDIT.md`, `docs/VIBE_STREAMING_PORT.md`, `docs/VALIDATION.md`, `tests/`, `scripts/validate.sh`.

## P02 — Shared playback, track and subtitle architecture

Create the missing per-session infrastructure so captions, bitmaps and DVD state do not become disconnected special cases.

**Dependencies:** P01. **Scope:** required.
**References:** U03, U05, U07, B02, B03, B04 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/MiniClientMediaBridge.java`, `src/main/java/org/opensagetv/webplayer/MediaProbe.java`, `src/main/java/org/opensagetv/webplayer/StreamOptions.java`, `src/main/java/org/opensagetv/webplayer/HlsSessionManager.java`, `src/main/java/org/opensagetv/webplayer/StreamCommand.java`, `src/main/webapp/js/miniclient-captions.js`, `src/main/webapp/js/miniclient-streaming.js`.

## P03 — DVB Teletext subtitle decoding and continuous presentation

Port the Vibe Level-1 subtitle-page behavior, including the OSD-hidden freeze fix, with server-safe multi-client ownership.

**Dependencies:** P02. **Scope:** required.
**References:** U03, U05, U06, U01, B04 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/MediaProbe.java`, `src/main/java/org/opensagetv/webplayer/HlsSessionManager.java`, `src/main/java/org/opensagetv/webplayer/StreamCommand.java`, `src/main/java/org/opensagetv/webplayer/CaptionsServlet.java`, `src/main/webapp/js/miniclient-captions.js`.

**Phase exit gate:** Visible, synchronized Teletext pages survive OSD hide, pause, seek and track changes in supported delivery paths without affecting other clients.

## P04 — DVB bitmap subtitles

Add actual DVB bitmap decoding and alpha-aware rendering; do not approximate bitmap subtitles as Teletext or text.

**Dependencies:** P02. **Scope:** required.
**References:** U03, U07, U01, E01, B03, B04 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/MediaProbe.java`, `src/main/java/org/opensagetv/webplayer/StreamCommand.java`, `src/main/java/org/opensagetv/webplayer/HlsSessionManager.java`, `src/main/java/org/opensagetv/webplayer/CaptionsServlet.java`, `src/main/webapp/js/miniclient-captions.js`, `src/main/webapp/css/miniclient.css`.

**Phase exit gate:** DVB remains a distinct, selectable bitmap path with correct timing, transparency, position and cleanup across all supported transports.

## P05 — Stock SageTV CC authority and virtual CC1/CC2

Port current Vibe selection/ownership rules and stock callback compatibility without coupling CC to file/DVD subtitles.

**Dependencies:** P03, P04. **Scope:** required.
**References:** U03, U06, U07, U10, B02, B05 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/MiniClientSession.java`, `src/main/java/org/opensagetv/webplayer/MiniClientMediaBridge.java`, `src/main/java/org/opensagetv/webplayer/StreamOptions.java`, `src/main/webapp/miniclient.html`, `src/main/webapp/js/miniclient.js`, `src/main/webapp/js/miniclient-captions.js`.


## P06 — Ordinary text, PGS and VobSub/file subtitles

Close the ordinary subtitle gap independently of broadcast CC and native DVD menu graphics.

**Dependencies:** P02. **Scope:** required.
**References:** U03, U07, E01, B03, B04 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/MediaProbe.java`, `src/main/java/org/opensagetv/webplayer/MediaSourceFactory.java`, `src/main/java/org/opensagetv/webplayer/HlsSessionManager.java`, `src/main/java/org/opensagetv/webplayer/CaptionsServlet.java`, `src/main/webapp/js/miniclient-captions.js`, `src/main/webapp/miniclient.html`.

## P07 — Native DVD protocol and pushed-media session

Implement the native MiniDVDPlayer wire session that the current browser bridge does not consume.

**Dependencies:** P02. **Scope:** required.
**References:** U04, U08, U10, U03, B02, B05 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/MiniClientMediaBridge.java`, `src/main/java/org/opensagetv/webplayer/MiniClientSession.java`, `src/main/java/org/opensagetv/webplayer/MiniClientSessionManager.java`, `src/main/java/org/opensagetv/webplayer/HlsSessionManager.java`.

## P08 — DVD MPEG-PS A/V conversion, timing and still menus

Make native DVD media actually play in the browser while preserving VM navigation and original timing.

**Dependencies:** P07. **Scope:** required.
**References:** U04, U09, U11, U12, B02, B04 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/HlsSessionManager.java`, `src/main/java/org/opensagetv/webplayer/StreamCommand.java`, `src/main/java/org/opensagetv/webplayer/MediaProbe.java`, `src/main/java/org/opensagetv/webplayer/MiniClientMediaBridge.java`, `src/main/webapp/js/miniclient-playback.js`.

**Phase exit gate:** Real DVD menu/title PS is converted and presented in the browser with correct audio, clock, cadence, still behavior and bounded streaming; protocol-only success is insufficient.

## P09 — DVD SPU subtitles, highlights and interactive navigation

Port authored DVD subpictures and menu interaction, not just main-feature video.

**Dependencies:** P08. **Scope:** required.
**References:** U08, U09, U12, U03 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/MiniClientMediaBridge.java`, `src/main/webapp/js/miniclient.js`, `src/main/webapp/js/miniclient-core.js`, `src/main/webapp/css/miniclient.css`.

**Phase exit gate:** Interactive root/submenu/title navigation, highlights, title subtitles, language/chapter selection and teardown work through the actual browser path.

## P10 — Disc sources, title selection and library metadata

Handle supported disc source forms and timeline metadata without hiding server filesystem or mounting failures.

**Dependencies:** P08, P09. **Scope:** required.
**References:** U03, U13, E02, B02, B06 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/MediaSourceFactory.java`, `src/main/java/org/opensagetv/webplayer/SageApiBridge.java`, `src/main/java/org/opensagetv/webplayer/MiniClientMediaBridge.java`, `src/main/java/org/opensagetv/webplayer/MediaProbe.java`, `src/main/webapp/miniclient.html`.

## P11 — Seek, Comskip, growing files and sustained buffering

Port relevant timeline/recovery fixes and retain quick startup followed by continuous reserve filling.

**Dependencies:** P02. **Scope:** required.
**References:** U01, U02, U03, U04, B02, B07 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/MiniClientMediaBridge.java`, `src/main/java/org/opensagetv/webplayer/HlsSessionManager.java`, `src/main/java/org/opensagetv/webplayer/RecordingFollower.java`, `src/main/java/org/opensagetv/webplayer/SageMediaServerSource.java`, `src/main/java/org/opensagetv/webplayer/ContinuousFilePump.java`, `src/main/webapp/js/miniclient-playback.js`, `src/main/webapp/js/commercial-skip.js`.

**Phase exit gate:** Measured seeking, source growth/EOF and sustained buffering remain correct under real playback and control stress, not just mocked buffer snapshots.

## P12 — Audio, playback controls and quality-policy parity

Adapt applicable Android playback settings and safety fixes to the browser/FFmpeg backend without advertising Android-only APIs.

**Dependencies:** P02, P11. **Scope:** required.
**References:** U01, U02, U03, B03, B04 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/StreamOptions.java`, `src/main/java/org/opensagetv/webplayer/StreamPlan.java`, `src/main/java/org/opensagetv/webplayer/StreamCommand.java`, `src/main/java/org/opensagetv/webplayer/TranscoderManager.java`, `src/main/java/org/opensagetv/webplayer/MiniClientMediaBridge.java`, `src/main/webapp/js/miniclient-streaming.js`, `src/main/webapp/miniclient.html`.

**Phase exit gate:** Browser-supported audio/quality/control behavior is verified and truthfully labeled; Android decoder selection, HDMI passthrough or receiver latency are not promised by browser settings.

## P13 — Remaining GFX, input, lifecycle and optional unified surfaces

Audit and adapt relevant renderer/lifecycle fixes while protecting the working full-browser display and long-press overlay.

**Dependencies:** P02. **Scope:** required.
**References:** U01, U10, U14, B01, B05 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/MiniClientSession.java`, `src/main/java/org/opensagetv/webplayer/MiniClientCrypto.java`, `src/main/webapp/js/miniclient.js`, `src/main/webapp/js/miniclient-core.js`, `src/main/webapp/css/miniclient.css`, `src/main/webapp/sw.js`.







**Phase exit gate:** Relevant graphics/input/lifecycle parity is tracked and regression-tested, with no blind negotiation of unsupported surfaces or loss of the accepted overlay/display fixes.

## P14 — Diagnostics, configuration profiles and server-share workflows

Bring over relevant troubleshooting and configuration behaviors with browser/server-specific security boundaries.

**Dependencies:** P02. **Scope:** required.
**References:** U01, U02, U03, U15, B01 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/MiniClientServlet.java`, `src/main/java/org/opensagetv/webplayer/TranscodeStatusServlet.java`, `src/main/java/org/opensagetv/webplayer/SageApiBridge.java`, `src/main/webapp/js/miniclient.js`, `src/main/webapp/js/miniclient-streaming.js`, `src/main/webapp/miniclient.html`.





**Phase exit gate:** Diagnostics and profiles are useful, bounded and secret-safe; any server/share mutation is explicit and independent of normal playback.

## P15 — Optional stock-compatible provider integration

**Phase status: PUBLIC STOCK-PLUGIN ALTERNATIVES QUALIFIED.** User2026-12-01
explicitly requested the missing optional DVD contract; WP15-002 now qualifies
the separate public-plugin revision5 consumer. Private Core extensions remain
unadvertised. Scope is stock232 Linux host Chrome/WebKit, not publication or
physical iPhone/Windows/Android/all-disc certification.

Track relevant upstream extension work without making it a requirement for the stock-server plugin.

**Dependencies:** P07, P08, P10. **Scope:** optional.
**References:** U01, U02, U03, U10 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `src/main/java/org/opensagetv/webplayer/MiniClientSession.java`, `src/main/java/org/opensagetv/webplayer/MiniClientMediaBridge.java`, `src/main/java/org/opensagetv/webplayer/TranscoderManager.java`, `docs/parity/DECISIONS.md`.

WP15-002 / VCE-026 / DVD-WEB-001 are ledger-complete to their qualified scope.
See docs/DVD_PROVIDER_CONTRACT.md and artifacts/results/WP15-002/RESULT.md.

**Phase exit gate:** Actual public-plugin alternatives and truthful stock
fallback qualified; new capability is proven with transformed TS packets,
decoded output and source-owned native recovery, not inferred from native DVD.

## P16 — End-to-end parity acceptance matrix

**Phase status: QUALIFIED SCOPE WITH TWO STARRED OBSERVATIONS — not an
unconditional all-formats/all-platforms PASS.** Other completed acceptance
rows are in the ledger; the two observations below are parked, not active
failures, and will reopen if they recur.

Prove the browser implementation on real playback paths rather than inheriting Android or mocked-test results.

**Dependencies:** P03, P04, P05, P06, P09, P10, P11, P12, P13, P14. **Scope:** required.
**References:** U01, U03, U15, B01 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `tests/`, `docs/TEST_PLAN.md`, `docs/VALIDATION.md`, `docs/parity/TEST_MATRIX.md`.

- [*] **WP16-003 — Caption matrix.** Validate Teletext positive and negative sources, DVB bitmap, CEA, ordinary text and file bitmaps with STV/local modes, language/service changes, offset, OSD hidden, pause and seek.
  **Status:** POSSIBLY_FIXED_NOT_REPEATABLE. Available scoped caption gates
  pass; the historical Safari tail stall might be fixed indirectly and no
  longer repeats. User requests a star, not a proven-correction claim or more
  identical retests. Preserve the original and reopen on recurrence.
  **Acceptance:** One intended caption owner, correct visible content/clear timing and no transport-specific subtitle loss.
  **2026-11-20 follow-up:** Actual iPhone142713 full original PMT/language/seek5→60/EOF/clear/reconnect/reopen PASS8, profiles/CC/observers restored, cleanup[]. Original203329 did not recur; cause remains unproven. Compact artifacts/results/WEB-115/INVESTIGATION_2026-11-20.md retains the distinction.
  **Current2026-11-19:** PARTIAL_AVAILABLE_FIELD. Original UK TS/HLS/Copy/QSV/software/fallback and real file bitmaps/CEA seek/clear pass stated scopes. WP04-007 actual PMT/language/EOF/reconnect and WP05-006 original708service1/absent2/return/seek now qualify their scopes. Partial708SWA/delay/character/style limits and missing broadcast services remain explicit; retain unclassified old failures, including203329 native tail stall despite later full8-row passes.
  **Evidence:** docs/parity/2026-11-17-ACCEPTANCE.md; current owning task ledger and compact results; docs/parity/CURRENT_FEATURE_MATRIX.md.

- [*] **WP16-004 — DVD matrix.** Exercise authored root/submenus/stills, multi-title and menu-less discs, physical audio mapping, SPU/highlights, chapters, time seeks and Stop/replay.
  **Status:** POSSIBLY_FIXED_NOT_REPEATABLE. Available scoped DVD gates pass;
  the historical chapter-start stall is the same parked WEB115 observation,
  might be fixed indirectly, and no longer repeats. Not all-disc certification.
  **Acceptance:** Real browser video plus authored menu interaction is required; protocol logs or main-title playback alone do not count.
  **2026-11-20 follow-up:** Installed WebKit143247 authored/chapter/Time Scroll accept/cancel PASS3, actual QSV encode/software decode, cleanup[]. Separate133015 HTTP observation timeout occurred with advancing pictures, not the original024848 chapter-start failure. No speculative production fix; compact artifacts/results/WEB-115/INVESTIGATION_2026-11-20.md.
  **Current2026-11-19:** PARTIAL_AVAILABLE_FIELD. Available authored root/still/nonfirst/PAL/sparse/ALADDIN/audio/SPU/chapter/seek/Stop and actual phone recovery scopes pass. This is not all-disc, high-rate scan, Windows or acoustic certification.
  **Evidence:** docs/parity/2026-11-17-ACCEPTANCE.md; current owning task ledger and compact results; docs/parity/CURRENT_FEATURE_MATRIX.md.

**Phase exit gate:** All required rows for advertised scope pass on the intended stock-server/browser paths; skipped, unavailable, mock-only and unresolved rows stay visible.

## P17 — Release, manifests and future parity maintenance

**Phase status: SCOPED BETA PUBLISHED.**
Local source/build/package/metadata and ledger subtasks are complete in their
recorded scopes. Original rollback testing was explicitly removed, not passed.
WP17-006 completed on explicit user2026-11-26 authorization. GitHub3.3.0 beta
is public; catalog PR132 is merged and its aggregate refreshed. This does not qualify deferred
platform/capability or starred observations, or authorize future releases.

Deliver independently verifiable builds and a durable parity ledger without regressing the working installation.

**Dependencies:** P01, P16. **Scope:** required.
**References:** U01, U02, B01 (see `docs/parity/SOURCES.md`).
**Existing integration points:** `README.md`, `handoff.md`, `CHANGELOG.md`, `BUILD_INFO.json`, `PROJECT_MANIFEST.sha256`, `scripts/package-local-plugin.py`, `dist/`.

Future upstream reviews require an explicit task, new pin and reviewed delta;
no background monitoring or future release authorization is inferred here.

**Phase exit gate:** Independent artifact/source validation, honest support notes, exact hashes, task evidence and a safe upgrade/rollback path are complete.

## Outstanding v3.2.23 field acceptance

The original Copy fallback OFF/ON and report comparison is complete in WEB-103
below; do not retain a duplicate active checkbox or rerun it as a new matrix.

## Checklist change ledger

- [x] **WEB-185 — VS Code Escape compatibility and 3.4.7 beta (2026-12-23).**
  The reporter confirmed 3.4.6 in Brave but not VS Code. A capture-phase
  `preventDefault()` fixture reproduced the baseline missing Options command;
  the scoped fix passes Chromium/WebKit input, local-dialog, PWA and package
  gates. Source PR #9 merged as `9a07715` after repository checks
  `51443703232` passed. All four downloaded release payloads matched
  `SHA256SUMS`; official catalog PR #152 merged and generated Linux/Windows
  V9 entries both use 3.4.7 and package MD5 `fb1c9b467c3b880cd6ed1b7d339584ba`.
  Issue #5 was updated with release and verification scope. WEB-183 remains
  open for the reporter's real VS Code/Guide retest; synthetic keys are not
  physical VS Code proof. Evidence:
  `workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-185/RESULT.md`.

- [x] **WEB-184 — publish Web Client 3.4.6 beta (2026-12-23).**
  Source PR #7 merged as `8e140b7` after repository checks run
  `51376613470` passed. The clean local build/package and affected
  Chromium/WebKit Escape plus PWA checks passed; four downloaded release
  payloads matched `SHA256SUMS`. The 3.4.6 beta release is published.
  Catalog PR #151 merged; the generated V9 catalog advertises both Linux
  `sagetvwebplayer` and Windows `sagetvwebplayerwindows` at 3.4.6 with
  package MD5 `444cc695e084ffdeb8683fda4d57dbcc`. Issue #5's prior
  reply was corrected and a release/retest reply posted. WEB-183 remains
  open for actual Guide keyboard confirmation; no physical field PASS.
  Evidence: `workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-184/RESULT.md`.

- [x] **WEB-182 — Web Client Escape opens SageTV Options (2026-12-23).**
  Issue #5 reported that Escape did nothing on the Guide. The browser mapped
  Escape to Back (75), and render-only mode consumed it locally. Unobstructed
  Escape now sends Options (29), including literal-keyboard and render-only
  modes; Shift+Escape restores the hidden toolbar. Backspace and Gamepad B
  remain Back, Gamepad Select remains Options, local dialogs retain Escape,
  and explicit user mappings still override the default. The affected Node
  mapping test, Chromium/WebKit DOM/transport mapping test, and Chromium
  render-only/layout smokes pass. No stock Sage.jar or STV change. Reporter
  Guide field verification is tracked separately as WEB-183.

- [x] **WEB-180 — Windows Web Client catalog identity (2026-12-22).**
  The published Linux/Windows 3.4.4 pair used one ID, so stock SageTV retained
  Linux before checking compatibility. Linux remains `sagetvwebplayer`;
  Windows is now `sagetvwebplayerwindows`, retaining the Windows x64 FFmpeg
  dependency and unchanged 3.4.4 package/MD5. Native stock `.185` MCP showed
  the failure, installed the corrected Windows ID via the plugin manager, and
  served Web health 3.4.4. Source PR #1 and official catalog PR #148 merged;
  the generated V9 catalog contains both distinct entries. Existing old-ID
  Windows installs require explicit migration care because both IDs name the
  same WAR; no automatic uninstall was performed.

- [x] **WEB-RELEASE-344 — scoped 3.4.4 beta publication (2026-12-19).**
  Source `34778d8` passed exact-head CI `50555860096`; the Java 8 WAR,
  installable ZIP, two descriptors and checksum file were published in
  [v3.4.4](https://github.com/opensagetv-vibe/opensagetv-vibe-WebClient-Plugin/releases/tag/v3.4.4).
  All five public assets were independently downloaded and SHA-verified;
  package SHA-256 is `8565d0a2dcc701cc3f05bd581918b235e98eab5c715c95bf2815e65b9dca5b7f`.
  Matching catalog PR145 merged; the generated catalog includes it. The affected
  Java, package and Chromium/WebKit suite passed; installed stock `.232`
  development evidence remains in WEB-177/178. Physical iPhone/Safari/VPN
  testing was waived for this release, not counted as PASS. WEB-177's physical
  A/V/Safari rows and the reporter's field acceptance remain open.

- [x] **WEB-178 — shared MIM producer and existing-producer fallback
  qualification (2026-12-18).** On stock `.232`, installed Chromium/WebKit
  start, seek, selected audio and near-EOF pass for eligible completed-file
  HLS, continuous HTTP MPEG-TS and WebSocket TS. Missing-provider playback
  was tested by temporarily disabling the optional MIM plugin through stock
  lifecycle APIs and restoring it. Growing, completed multi-file, authored
  DVD, adaptive HLS, caption-selection and 480p cases retain and pass their
  existing producers. Final test recordings and sessions retired to zero
  activity. Physical Safari, all GPUs and shared routing of excluded sources
  are not inferred. Evidence:
  `workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-178/RESULT.md`.

- [x] **WEB-AMD185-CC-001 — RX5500 installed Web CEA-608 renewal after seek
  (2026-12-17).** The repeated identical pop-on caption was being suppressed
  before its 16-second source-time lease could renew. Web now renews unchanged
  nonempty cues at most once per second without repainting; silence still
  clears. Focused 28-caption tests, 76-asset/240-class package verification,
  stock-manager development install `3.4.3.20261217.1` and served-byte hash
  pass. Installed Chromium and isolated WebKit each pass actual RX5500 VA-API
  in-place rate, decoded A/V, CC1 after rate/seek and EOF clear. One
  back-to-back WebKit control timeout remains recorded; a later guarded
  Chromium-then-WebKit repeat passed. No sustained concurrent-client stress
  pass is inferred. Parent STOCK-020 genuine live/growing remains open with
  no lab capture input. Evidence: stock owner
  `output/results/STOCK-020/AMD185_WEB_CAPTION_20261217.md`.

- [x] **WEB-INTEL185-FULLGPU-001 — scoped installed follow-up PASS
  2026-12-15.** Chromium and WebKit on `.185` pinned Mesa26.2.4/manager `.21`
  pass actual hardware decode/filter/encode, captions, ordered seeks and EOF.
  Web build is unchanged private3.4.2.20261215.1. No physical iPhone,
  newer-driver, other-vendor or client rate-control certification. See stock
  owner full-gpu-workaround/RESULT.md.

- [x] **WEB-INTEL185-EOF-001 — completed-file Web HLS workaround scoped
  PASS 2026-12-15.** Web requests the private MIM capability only for a
  confirmed completed HLS source, never growing/Copy/older-provider paths.
  Primary video and original-video caption tap use the same EOF bound.
  Chromium/WebKit startup, CC, ordered seeks and EOF pass on the installed
  stock Intel185 test server. Private Web3.4.2.20261215.1; no public release
  or full-driver/runtime-rate claim. Parent STOCK-020 remains open. Evidence:
  stock owner `output/results/STOCK-020/eof-loop-plugin/RESULT.md`.

- **WEB-172 follow-up2026-12-14 - scoped probe policy complete.**
  Honor Owned Stream GPU Decode Off before health/stream capability probing,
  isolate Off cache entries and preserve On/DVD reuse. Five-vendor finite fake-
  process/refusal, provider bridge,76 pipeline and cache/lease checks pass.
  Normal-manager private3.4.2.20261214.2 loads after recoverable exact stale-Jetty
  cache retirement; all extracted WAR entries match. Final actual Arc Chromium/
  WebKit HLS rates/captions/seeks/EOF, strict A/V and byte-prefix log audit pass
  with zero unwanted decoder/VPP probes, assertions or segfaults. No physical
  phone or failed full-hardware qualification. Parent STOCK-020 remains open.
  Evidence: stock owner output/results/STOCK-020/assertion-fix/RESULT.md.

- [x] **WEB-174 -3.4.2 publication/reply (2026-12-14).**
  User-authorized narrow source excludes unrelated WEB-172 edits. Focused
  Java/file18/disc8/startup/package/PWA gates pass; normal-manager snapshot
  190554 hot-reloads exact WAR36950e1d/parser182d462c with stock20 unchanged.
  Actual Chromium MPEG-TS and WebKit HLS spaced-fixture playback35s and
  production Pause/resume pass. Stock232 imported3.4.1 baseline already played;
  raw reporter URL failure is proved separately by Java, not that wire route.
  Corrected timestamp metadata; exact-source a734682 CI49369453739 attempt2
  passes after a preserved Maven429 download failure. Public v3.4.2/five assets
  byte-match the qualified package. Catalog PR135 merged76c08f2; official
  generated refresh42b38da preserves355 entries/unrelated descriptors and
  MD5c60ac125. Immutable and fresh public master pair verify; an older default
  raw checksum cache is separately recorded, not hidden. Reply20399769 gives
  update/retest steps. No GPU/Core/FFmpeg change or reporter live-TV PASS.
  Final stock/activity/encoder and cleanup receipts:
  `../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-174/RESULT.md`.

- [x] **WEB-170 — original connection field follow-up (2026-12-14).**
  Reporter mickgeller confirms in Community368 comment20397220 that updating
  the Web plugin works. This closes the original startup/retest scope without
  claiming independently captured container DNS or GTX1660/GPU qualification.
  New live playback error20398161 is separately owned by WEB-173.
  Saved comments/screenshot: output/results/WEB-173 under this project's workspace.

- [x] **WEB-173 — screenshot investigation and local parser correction (2026-12-14).**
  Exact released-source Illegal-character/index33 failure reproduced, caused
  by constructing a URI from an OPENURL filesystem path with raw spaces.
  Normalize spaces alongside existing backslashes before parsing; existing
  percent escapes decode once, literal plus and authorization remain intact.
  Eighteen path/file-identity checks pass with Java11 targeting Java8. The
  full Java compile, disc-source8/8 and MiniClient protocol smoke pass. Initial
  extra compile missed host Jetty utilities; the standard pinned dependency
  preparer corrects that test classpath. Correction remains local; active
  release/installed/field acceptance stays open.
  Evidence: output/results/WEB-173/RESULT.md under this project's workspace.

- [x] **WEB-172** — owned-stream decode selection complete2026-12-14.
  Parent STOCK-020 remains failed/open. Web now honors the optional provider's
  Owned Stream GPU Decode Off preference for ordinary streams, retaining the
  selected hardware encoder and accurate software decode/filter diagnostics.
  Cached capabilities/default/old providers remain intact. Bridge/76 pipeline
  checks, normal-manager private3.4.1.20261214.1, actual intended producer argv,
  and final Chromium/WebKit software/caption seeks/EOF pass. The candidate
  VAAPI encoder asserted before video; this is not an Intel rate pass. No MCP
  playback dependency or publication. Evidence: sibling stock GPU owner
  output/results/STOCK-020/handoff-20261214/RESULT.md.

- [x] **WEB-171 — 3.4.1 publication/reply (2026-12-14).** User-authorized
  source3b8a39d and exact-source CI49309442258 pass; full local source/unit/
  generated-media, deterministic/package and prior installed browser scope pass.
  Public beta releasev3.4.1's five assets byte-match; WAR43c7e6ef/installer55a3583a.
  Catalog PR134 mergesef6ef683; official generator refreshad06b963 preserves all
  355 entries and unrelated descriptors. Public Git-blob MD5c41d7d85 verifies.
  Windows source line-ending refresh stopped before commit; conversion-disabled
  checkout preserves official generator bytes, including canonical mixed upstream
  endings, with exact staged/public checksum proof. Reply20391983 on Community368
  covers update/retest, NVIDIA driver/runtime/UUID/video libraries/actual-output
  requirements and unpublished GPU-image boundary. No new FFmpeg/Android/Mesa/
  image release, hardware PASS or field closure. Evidence:
  `../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-171/RESULT.md`.

- [x] **WEB-170 — 3.4.1 implementation and stock232 startup scope (2026-12-14).**
  Public local IsClient=false selects loopback without resolving the advertised
  Docker hostname; explicit/remote addresses and ports remain authoritative.
  Startup exceptions retain endpoint, stage and cause class. Five focused Java
  suites, Java11/Java8-target build,76 packaged assets/240 class versions,
  exact metadata/package checks and eight Chromium/WebKit PWA gates pass.
  Normal manager jobdedd2199424344d589fffa2878fd7ab9 returns RESTART;
  no request replay. Guarded idle232 restart loads3.4.1 snapshot135254 with
  exact WAR43c7e6ef and unchanged installed stock20. Both browsers pass default
  and explicit-address rendered UI/input/diagnostic/cleanup rows; installed
  explicit DNS failure preserves UnknownHostException without local substitution.
  Baked-versus-installed manifest mismatch, private-JS observer timeout/short
  UI-cleanup window and pending-RESTART assertion were tooling defects;
  evidence retained and bounded scripts corrected. Active field parent stays
  unchecked. No public release/reply, Core/FFmpeg replacement, GPU matrix or
  185/AMD sequencing change. Exact package/results:
  `../../workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-170/`.

### 2026-12-14 — WEB-170 investigation checkpoint

Discussion368 and its original diagnostic ZIP reviewed; checksum-verified facts,
released-source trace, local Java failure reproduction and existing URL workaround
recorded in the owning workspace result. Remote DNS/exception and successful UI
retest remain unavailable; active WEB-170 stays unchecked. No code or server
change, public reply or hardware qualification. Execution-order review leaves
Intel185-before-AMD unchanged; this follow-up depends on external field evidence.

- [x] **PUBLISH-002 - Coordinated tested publication (2026-12-09).**
  Published Android0.5.117, Web3.4.0 beta, FFmpeg Plugin0.1.42/MIM0.4.40,
  Core MCP0.1.29 and optional Client Extension0.1.31. Exact-head source CI,
  local affected suites, fresh APK/WAR/packages and public asset digests pass.
  Catalog PR133 merged9bc782ae; official355-entry XML/checksum and eight
  descriptors byte-verify, nine unique public packages independently hash.
  XMLTV source-only/private SageMC/container source updates pushed. Docker
  PR1 head9d42775/source CI passes: ordinary stock image8 runtime gates,
  PNG/group tests,26 source contracts/18 checker tests. All129 inherited
  files unchanged; Ken retains Docker Hub publication. No production install,
  physical matrix replay or WSL resume. STOCK-016/017 remain ON HOLD; existing
  unsupported/failed GPU and unresolved field rows are not changed to PASS.
  Private email audit passes. Compact receipts: artifacts/results/PUBLISH-002.
  Raw completed-run logs/staging retire recoverably to root deleteme.

- [x] **WEB-169 — RTX2060 Windows172 affected current-runtime consumers.**
  Parent MIM-WIN-004/providerWIN004/STOCK-015: native-first, then dedicated WSL
  NVIDIA. Exact commissioned172/original pin, actual requested hardware/path,
  current Web pacing/HLS/HTTP/WS, growing source position/write-head/caption
  clearing/audio/pause and affected in-place output continuity; Chromium/WebKit,
  not physical iPhone. Preserve prior matrix and explicit failed fallback rows.
  Final settings/stock/owners/tuner/cleanup. No175/232/Pro/publication.
  Completed2026-12-09 to the recorded scope.
  Scoped complete2026-12-09: native Windows172 first, then dedicated NVIDIA
  WSL113; supported Non-Pro1259/Chromium/WebKit recorded/growing/source/audio/
  caption/seek/pause and same-process packet-rate gates pass. Final native37/
  Linux20 stock, current215 preferences, settings, exact tuner and exclusive WSL
  ownership verify. Old unused image and finite awake lease retired; permanent
  plan/WSL keeper preserved. D3D12/VAAPI failures and unexplained host/browser
  observations remain non-PASS. No Core/Pro175/232/publication change.
  Evidence: artifacts/results/WEB-169/RESULT.md and parent STOCK-015/QUALIFICATION.json.


- [x] **WEB-168 — Native Linux225 RX5500 browser acceptance.** Parent STOCK-013/
  MIM-AMD-LINUX-001: actual Chrome/WebKit HLS/continuous HTTP/WebSocket plus
  selectable supported filters/audio/captions, startup/replacement seeks,
  pause/source/EOF, constrained-network adaptation/recovery and growing input.
  Native in-place output must be independently proven before its consumer gate;
  unavailable encoders/profiles remain explicit. Restore opt-ins/settings and
  independent idle; no physical iPhone/Unraid/Windows inference or publication.
  Native800kbps follow-up: bound undelivered encoder lead using existing owned
  buffer-ahead feedback, retaining the30s client target/min-max/cooldowns. A
  client cannot rewrite the server's already-encoded old-rate backlog; smaller
  client reserves or content-skipping are not acceptable substitutes. Requalify
  affected native-rate/pressure/LAN-buffer gates; old non-native pacing remains
  unchanged. Android044 must evaluate its native800kbps counterpart before
  inferring that the Web-specific auxiliary-pipe correction is applicable there.
  Completed2026-12-08 to the recorded native225/RX5500 scope. Final40 stock
  hashes, INI/engine/settings, exact tuner3 release and idle pass; compact
  results retain MIM40 source-frame proof and explicit browser observations.
  Raw completed captures retired recoverably; no Core/Pro/publication change.

- [x] **WEB-167 — RX5500 WSL native VAAPI rate consumers.** Completed2026-12-08
  on final manager110534/MIM38 portable3774: Chrome655→1005/WebKit742→875kbps,
  unchanged encoder identity and advancing consumer,120s replacement seek,
  captions/Off clearing and same-producer pause/resume pass. Site opt-in and
  independent idle/writers restore; final parent stock/settings preservation
  verifies. Cold Chrome17.048s full startup is explicit, not replaced by3.254s
  callback clock. See artifacts/results/WEB-167/RESULT.md/EVIDENCE.json.
  Software MPEG2 decode/filtering, no phone/Pro/Core/publication claim.

- [x] **WEB-166 — Native RX5500 AMF in-place consumer qualification.**
  Completed2026-12-08, parent MIM-AMD-WIN-002/FFMPEG-AMD-WIN-002. Chromium
  731.975→910.899kbps/WebKit769.373→907.007kbps for750→900 with unchanged
  encoder, actual pictures/audio/captions,120s seek/clearing and pause pass.
  No production WAR change; final stock/settings/restoration verified by parent.
  See artifacts/results/WEB-166/RESULT.md; no physical phone/publication claim.

- [x] **WEB-164 - RX5500 native Windows first, then Docker browser acceptance.**
  User2026-12-07, parent MIM-AMD-WIN-001/STOCK-012. Native AMF output/filters/
  selected tones/adaptation/real growing and separate WSL VAAPI38 recorded/six
  true growing Chrome158/WebKit rows pass. Actual HLS/HTTP/WS A-V/CC/seek/pause/
  source/EOF/protocol,24 selected-tone observations and800kbps down/up retain
  scope. WEB-165 fixes proven primary-video progress overcount without changing
  the target; final reserve25.115-27.976s. Test-only audio epoch custody and
  growing-edge target guards correct faulty oracles, not production playback.
  WebKit12.981s source-HLS outlier/older browser and host/driver failures stay
  explicit; VAAPI same-process bitrate does not change. Final213141Z stock20/
  native38/runtime/INI/WAR/tuner/zero owners verify. Combined timings preserve
  exact platform/metric; no iPhone/Pro/Core/publication. See
  artifacts/results/WEB-164/RESULT.md and STOCK-012/CONSUMER_SUMMARY.json.

- [x] **WEB-165 - Account for encoded-video pipeline lag in producer backpressure.**
  Parent WEB-164/STOCK-012. Actual163124Z HTTP fails reserve14.970s: primary
  video span80.480s versus mixed-output progress94.374s. Reuse the established
  NVENC primary-video PES clock for controlled H264 VAAPI continuous TS; flow
  gate/target/feedback, HLS, other encoders and Core/MIM remain unchanged.
  Original15 gate/14 clock tests plus affected compile/package/playback gates
  pass. Normal-manager Web1640/WAR0d2625f8 installs with protected stock20 and
  unchanged runtime/INI. Actual native Chrome164537Z and Linux WebKit165654Z
  pass all three routes,18 seeks, captions/clearing, pause/resume, EOF and
  protocol checks. Chrome reserves25.115/26.165/25.858s; WebKit25.244/25.820/
  27.976s meet the unchanged20s minimum/30s target. Final zero owners verified.
  See artifacts/results/WEB-165/RESULT.md. Parent164/012 remains active for
  remaining AMD Docker acceptance; no phone/Android change or publication.

- [x] **WEB-163 - Native Windows185 Intel browser qualification** (2026-12-07).
  Parent MIM-INTEL-WIN-001. Recorded HLS/HTTP/WS, QSV/CPU filters, audio/CC,
  adaptation, pause/seek/source/EOF and protocol evidence retains exact scope.
  Real tuner3 recording129697:074922Z Chromium HLS/HTTP,075443Z WebKit three
  routes and075854Z native Chrome158 WS all seek and decode beyond the old
  write head. QSV hardware decode/filter/encode and exact UHD770 process/DXGI
  identity verify.074922Z older Chromium153 WS seek's pre-handshake HTTP
  fallback remains FAIL, not retried into PASS or an encoder defect. Native
  job/source/process and independent cross-server loan guards pass15 scope/
  7 recording tests; the initial pool-mismatch refusal is harness-only.
  Final080108Z setup/tuner/zero owners,080112Z stock36/engines and080238Z
  task/power release verify. See artifacts/results/WEB-163/RESULT.md and the
  owning native CONSUMER_SUMMARY.json. No physical iPhone/WSL/publication.

- [x] **WEB-162 - Windows226 WSL2 Docker GPU consumer matrix.** Parent STOCK-011.
  After MIM-WSL-001 native qualification, test actual Chromium/WebKit selectable
  HLS/HTTP/WebSocket, GPU filters and supported adaptation/start/seek/CC/audio/
  source/EOF/growing paths independently on NVENC and D3D12 VAAPI. Fix proven
  browser/owning-plugin defects, retain stock Core and Linux compatibility;
  unsupported native capabilities are explicit, never inherited PASS.

  Completion2026-12-06: available Windows226 qualification is complete to the
  recorded scope, with unsupported/failed capabilities and host unknowns
  explicit. Earlier pending statements above are retained historical context,
  not remaining gates. [Final result](../opensagetv-vibe-container/artifacts/results/STOCK-011/RESULT.md); exact compact evidence and
  retirement references are recorded there. No publication or Pro update.

- [x] **WEB-161 - Windows NVIDIA remaining startup/socket qualification.**
  Parent MIM-WIN-003. Investigate the retained strict-WebSocket seek timeout,
  preserve fallback-versus-requested-route distinction, reproduce with bounded
  native/browser/network evidence and fix proven owning defects. Repeat only
  affected Chromium/WebKit startup/seek/caption/cleanup rows, and any newly
  qualified Windows runtime dependency. No physical iPhone or release claim.
  Latest web161.2 strict WebKit full controls/source/EOF/cleanup PASS in
  20261206T043259Z-installed-playback.json; interrupted earlier WebKit is not
  counted. Both quick forced-cold-socket HTTP fallback/seek rows PASS052225Z.
  Full fallback052708Z is interrupted by host network loss, not a pass.
  After user reboot,054204Z Chromium full fallback passes; WebKit catches one
  asynchronous null-emitter error after source changes. Focused054712Z WebKit
  repeat passes with stack capture armed. Strict054925Z Chromium/WebKit protocol,
  all controls/EOF/source and zero-owner cleanup pass; original page-error cause
  remains unproven, not silently fixed. Preserve interrupted evidence even when
  final APIs fail; three finalization tests pass. Parent closure remains open.
  Follow-up web161.3 reproduces an identical pinned-vendor inline-destroy
  null-emitter race with real MPEG-TS in both host engines, without a server.
  Production retirement drains queued vendor callbacks before destroy; Stop
  pauses immediately and replacements wait for old video-element custody.
  Ten actual-vendor control/production rows (actual replacement frames in both
  engines),24 adapter/127 playback groups
  and both25-case DOM suites pass locally. Original no-stack occurrence remains
  inferred, not retrospectively proven. Candidate1710 is manager-installed after
  user recovery; WebKit actual VAAPI HLS/HTTP/WS startup/seek/CC/cleanup passes
  174157Z, with honest encode-only status. Affected full source/fallback checks
  and parent closure remain, not replaced by offline evidence.
  Scoped result: artifacts/results/WEB-161/LIFECYCLE.md. No historic native
  failure or parent checkbox is converted into PASS from this offline gate.

  Completion2026-12-06: available Windows226 qualification is complete to the
  recorded scope, with unsupported/failed capabilities and host unknowns
  explicit. Earlier pending statements above are retained historical context,
  not remaining gates. [Final result](../opensagetv-vibe-container/artifacts/results/STOCK-011/RESULT.md); exact compact evidence and
  retirement references are recorded there. No publication or Pro update.

- [x] **WEB-160 - Windows NVENC same-process consumer qualification.**
  Completed2026-12-06, parent MIM-WIN-002/FFMPEG-WIN-002. Both actual host
  Chromium/WebKit retain exact encoder PID/start through measured750→900kbps,
  three seeks, captions/Off, same-producer Pause/Play, source changes and EOF.
  Unchanged installed WAR9acf; Windows read-only witness normalizes native dot
  paths but keeps exact engine/producer custody. Original settings/site/stock
  and zero owners verified. Results/WEB-160; not Android Push/phone/release proof.
- [x] **WEB-159 - Stock Windows226 RTX2060 hardware transcoding.**
  Completed2026-12-06, parent STOCK-010.22 distinct targeted filter/delivery
  rows, full HTTP/HLS controls, separate actual WebSocket, all six growing
  source rows and paced800kbps/80ms adaptation/recovery pass. After pcuser
  storage change, fresh six browser delivery rows pass. Earlier WS connect
  timeout/fallback remains UNPROVEN with minimum raw evidence, not a fixed
  transport claim. Stock/guide/source/settings protected. Results/WEB-159;
  the earlier in-place limitation is separately superseded by160, not rewritten.

- [x] **WEB-158 - Extended NVIDIA concurrent/network/live qualification.**
  User2026-12-05/MIM003: installed225094606/web158.1/WAR0a94526a fixes a
  proven40s delivery stall client-side: keep healthy producer, pace loader
  retry/reload same manifest. Actual Chrome/WebKit six-encoder loaded start/
  seek, measured isolated down/up,40s outage/10s reconnect/CC and both native
  HLS/Push three-client comparisons pass with native encoder/A-V unchanged.
  127 playback/26 DOM/other focused Node/package/18 served checks pass. Final
  independent stock20/engine/INI/healthy/zero jobs-clients-recordings and
  settings/power restore. Read-only timeout/guard failures remain attributed;
  no guessed idle or replayed mutation. Generated growing/HEVC external only,
  no new tuner/phone/other GPU/Core/release claim. Results/WEB-158 retains
  compact before/after and recoverable raw retirement. No executable row.

- [x] **WEB-157 - NVIDIA same-process bitrate control.**
  MIM-NVENC-002/provider optional supportsEncoder retains old QSV-only fallback
  and pipe/TS/Copy/B-frame restrictions.11 command/four browser settings gates
  pass. Normal-manager225083859/WAR79a31215; actual Chromium/WebKit HLS
  same encoder PID/startTicks,750/900 targets measured749/902 and749/900kbps,
  advancing picture/clock/A-V/captions and stock120s seek pass. Corrected
  harness context shadowing, no false product fix. Site restored/zero owned
  resources/stock20 unchanged. No physical iPhone/live/Windows/TS-adaptation/
  publication claim. Exact data: artifacts/results/WEB-157/RESULT.md.

- [x] **WEB-156 — NVIDIA selectable server-filter matrix (2026-12-05).**
  Parent STOCK-009;54 strict start/seek rows cover both host engines, all three
  deliveries and all nine Auto/On/Off × Auto/YADIF/BWDIF choices. Actual NVDEC/
  NVENC and CPU-versus-GPU filters are independently witnessed.36 output pixel
  cases plus software/moving references explain the BWDIF synthetic-ID limit;
  no universal comb-free claim. Control-inclusive outliers and prior fallback
  attempts retained. Five evidence unit tests pass; no production Web/Core
  change, physical phone claim or publication. See results/WEB-156/RESULT.md.

- [x] **WEB-155 - Stock Ubuntu225 RTX2060 (2026-12-04/05).** Parent STOCK-008.
  NVENC-only320x180 Java preflight, primary-video PTS flow clock and true
  loopback127.0.1.1 local recognition fix three real owning-plugin defects.
  Focused Java/Python/package gates and actual Chrome/WebKit six recorded plus
  six live delivery rows pass GPU/A/V/seek/CC-Off/pause/source/EOF; LAN up1250
  and actual800kbps down400/stable seek/recover500 pass both engines. Normal
  manager221823/WARa7ebe75c, protected20, restored borrowed tuner/settings and
  final idle verified. Existing Linux native-HLS boundary remains explicit;
  test-auth/clock/TCP observations are not production fixes. No publication,
  NVENC in-place or phone claim. See artifacts/results/WEB-155/RESULT.md and
  parent STOCK-008 compact results; completed raw evidence retired recoverably.

- [x] **WEB-153 - Current-build physical iPhone session (2026-12-03/04).**
  Parent WEB-127; current web154.1/manager231534/WAR194940a3 on stock232.
  Earlier startup/seek/fixed1000/4000/8000/automatic native8000/MSE pressure/
  bounded repair/live rollover/EOF/DVD/CEA708/landscape rows retain their exact
  builds and limits. Resumed actual portrait011838Z passes ten BLE keyboard
  rows: grouped recordings, Info without Watch, guide614 programmes/107 logos,
  two-axis scrolling/sticky headers, fitting details/Info, imported folders/
  Info and exact20905 fullscreen Play with12 new frames. Synthetic DOM focus,
  search/view setup and grid offsets explicitly labelled; no physical-finger,
  actual WAN, casting or acoustic claim. Corrected field-only source/retained-
  view observers; expected modal refusal preserved. Original uncaptured Info
  response is not asserted proven. Final profiles/decoder/observers/stock20/
  zero encoders/keeper OFF pass; owned raw retired recoverably. See
  artifacts/results/WEB-153/RESULT.md. No production or publication change
  in this portrait follow-up;175 untouched,225 asleep.

- [x] **WEB-127** — physical native integration completed2026-12-03/04UTC.
  Current web154.1 seven-step Native ramp reaches8000 (8198.633kbps measured),
  full QSV, Pause/seek/EOF/exact restoration. Actual MSE latency-pressure
  down/up and WEB-154 same-producer native buffered-stall repair qualify their
  separate scopes. Not physical WAN/in-place/all-vendor certification; retain
  historical Linux-native and artificial8x observations. Parent ADAPT-001;
  results/WEB-127/AUTOMATIC_TEST.md and results/WEB-153/RESULT.md.

- [x] **WEB-154 (2026-12-03) - Native buffered-stall control and client repair.**
  Parent WEB-153. Actual Native/no-adjustment control230756Z stays frozen60s
  after latency removal with8.92s buffered. Extend existing same-producer
  repair only for20s stale actual pictures AND clock, running exact source,
  visible foreground grace; keep intent/source/remote/DVD/EOF/async guards.
  Current stock232231534/WAR194940a3 passes124playback/35Core/22experience/
  9streaming/settings/Java8-package/PWA8/18served/20stock plus installed
  Chromium/WebKit start/seek. Actual phone232115Z invokes one permitted MSE
  repair, SAME producer b41834cf, resumes55.37→56.21s after latency removal;
  no server Seek/Watch/new producer or settings loss,27intercepts all released.
  Scope is bounded repair, not a proven low-level/native-network root cause or
  publication. See artifacts/results/WEB-154/RESULT.md. Original before/after
  raw evidence retires only after compact reconciliation.

- [x] **WEB-150 - Shared30s buffer default and Unified Graphics default.**
  Completed2026-12-03: new/reset/missing30s/Auto/Unified On, explicit saved
  values preserved and shared target choices. Original35 core/120 playback/
  20 TS, P13/defaults/settings/PWA/source/package gates retain exact scope.
  Current stock232065732/WAR93c85fc3 serves18 exact assets; both-host actual
  HLS/30s ramp/reserve/pause/seek from WEB-152 plus current continuous HTTP
  074928 two starts/two120s seeks and28.6-30s reserve pass with no page errors.
  Host wall start1.927/2.718s and seek1.921/1.785s are not Android callback
  timings. Final0recordings/UI/clients/media sockets/writers, stock20/native/
  INI unchanged. One earlier guard correctly refused a disconnected retiring
  native UI; read-only idle then retry, no forced interruption. Android288-key
  source inventory refreshed for target/startup controls, not automatic parity.
  See artifacts/results/WEB-150/RESULT.md. No phone/Pro175/publication or broad
  matrix replay; workspace order reviewed626, current batch complete.

- [x] **WEB-152 - Qualify shared ADAPT-006 switching ramp.** Completed2026-12-03
  to host/Linux scope. Exact normal-manager065732/WAR93c85fc3 serves18 current
  assets with stock20/native/INI unchanged. Chrome seven real automatic steps
  2000-to8000; fresh packets8097.604kbps/3.003001s, monotonic DTS/renderD128.
  WebKit three changes to3850 (packets4032.380kbps), actual clock/frames,
  pause/resume/42s seek, saved ceiling and final0/0/0 activity. WebKit real
  per-body1000->8000kbps pressure reduces750 then recovers900, no target/policy
  injection. Local103 lifecycle/negative/package/PWA gates retain exact scope.
  Old extracted classes corrected with fresh normal packaging, never installed
  file copying; new timestamp preflight guards it. First fresh4800 snapshot
  failure and one WebKit startup IPC hang remain unproven, not claimed fixed;
  current sustained-output gates pass. See artifacts/results/WEB-152/RESULT.md.
  Android/provider task ownership remains independent; no phone/physical WAN,
  Pro175 or publication claim. Workspace order reviewed, focused settings remain.

- [x] **WEB-151 - Diagnose current8000-ceiling adaptive-rate limit.** Read-only
  QSV3100kbps/controller `handoff-budget` proves the shared two-switch cap.
  Code-derived2000→2500→3100 is not a captured historical trace. No production
  policy or current playback change. See artifacts/results/WEB-151/RESULT.md.

- [x] **WEB-149 — Bound Web producer read-ahead like Android Push (2026-12-02).**
  Existing browser state reports supply the configured reserve; one producer
  uses portable auxiliary-copy pipe backpressure, reusing caption output. No
  encoder restart, bitrate/quality reduction, extra poller or stock Core change.
  Client-only download throttling cannot bound that independent writer, so the
  owning Web plugin provides the gate. Targeted local/source/ownership/package
  and actual Chrome/WebKit HLS/HTTP CPU/start/seek/pause/caption/EOF/outage rows
  pass, including parser-free Off, adaptive smoke and retained buffered seek.
  Evidence: artifacts/results/WEB-149/RESULT.md and FINAL_STATE.json. Preserve
  timing outliers, unmatched baseline and Copy/DVD/pipe/concat/physical limits.

- [x] **WEB-148 — Investigate Web CPU peaks versus Android Transcoded Push.**
  Read-only stock232 samples prove actual HLS/QSV+GPU filters, one worker,
  7.38–7.41x production and dominant FFmpeg145–165% CPU. Caption/GC observations
  and unknown exact Java startup cause remain distinct. Source inspection
  identifies unpaced file-backed production versus Push capacity/backpressure;
  bounded producer-lead work is recommended, not implemented or A/B-qualified.
  Evidence: artifacts/results/WEB-148/CPU_INVESTIGATION.md. Playback/settings and
  stock Core unchanged. Closure is investigation only, not a performance fix.

- [x] **WEB-147 — Default Web delivery to continuous HTTP MPEG-TS (2026-12-02).**
  New/reset browser/server profiles agree; saved player choices, HLS adjustment,
  DVD and permission-controlled fallback/strict refusal remain. Actual stock232
  normal-manager192939/WAR9522377b passes both-engine starts/six replacement seeks,
  targeted JS/Java/defaults/settings/PWA/package/18served/20stock/nine non-Web
  hashes/finalidle0 checks. Evidence: artifacts/results/WEB-147/RESULT.md and
  FINAL_STATE.json. No Android/phone/publication claim; raw retirement is
  recoverable under workspace deleteme, not permanent deletion.

- [x] **WEB-146** - Final ordering follow-up184701/WARbff57d0e qualified2026-12-02:
  optional monotonic sequence rejects older arrival after newer acceptance;
  both engines/HLS-HTTP TS pass12 completed seeks/four genuine older requests
  refused, current66 custody/120 playback/22 experience plus affected gates,
  package/PWA/10served/20stock/nine non-Web hashes/finalidle0. Native wire/STV
  handling is unchanged; prior four actual STV rows remain attributed below.
  No blind replay, guessed clock, Pro/Core/phone/publication change.
  Prior182109 candidate qualification (retained exact scope):
  2026-12-02 scoped guarded buffered-seek implementation and
  affected qualification complete. Stock232 normal-manager182109/WAR670110c4,
  six final host starts/16 seeks plus four stock/SageMC rows/12 real taps pass.
  Eligible same-producer target frames27.8–122.9ms; actual stock file clock
  matches. Both engines pass a genuine four-second completed-state delay with
  real-frame witness retention, not an early ACK. Refusal/deadline/caption/
  stale/source/Stop/Flush/newer-intent guards retain qualified replacement.
  Selected120 playback/22 experience/61 custody/8 servlet plus native/quality/
  caption/probe/package/DOM/PWA gates, exact10served/20stock/nine non-Web
  runtime hashes and finalidle0 pass. Preserve failed guard/observer/absolute-
  vs-file-clock/auth/reload/TCP attempts and partial rows. Native STV/backward/
  live/DVD/unknown/active captions stay replacement; no new EOF/physical phone,
  new-producer decoder reuse, Core/Pro/Android/175/185/commit/publication claim.
  Evidence: artifacts/results/WEB-146/RESULT.md,COMPARISON.json,GATES.json,
  FINAL_STATE.json and recoverable raw RETIREMENT.json. Original source/parent:
  WEB-144/145 user-authorized startup/seek improvement batch.

- [x] **WEB-145** - Startup preparation scoped complete2026-12-02. Normal-manager
  stock232171122/WAR2cdb537e implements matching positive hardware reuse across
  idle, QSV complete-pipeline encoder dedup, selected-library preparation hints
  and compact actual status260B versus8139B. Selected118 playback/46 hardware/
  15 public-profile/46 native-clock,package/PWA and actual host HLS/TS/caption/
  Pause/EOF/shaped-rate/seek/stable-tail/DVD-menu checks pass. Real330s idle
  new connections retain full GPU with12/20ms capability checks and actual
  first picture1.580/1.960s. Preserve cold costs,connect outlier,failed memory/
  post-DVD-cache preconditions,withdrawn early-MSE/slower two-segment trials and
  exact proof boundaries. Stock20/other runtime/INI hashes restored; no phone,
  Pro,Core or publication change. WEB-146 remains separate,not advertised.
  Evidence: artifacts/results/WEB-145/RESULT.md,COMPARISON.json,GATES.json,
  FINAL_STATE.json and recoverable raw RETIREMENT.json.

- [x] **WEB-144 - Phase-aligned browser latency methods investigation.**
  Compare real control/start-event/frame phases with Android OPENURL/FLUSH,
  two serial baselines plus browser-only TS-load overlap/progressive HLS and
  selected-library preload/repeat trials.20 successful host startup rows and
  48 seeks; corrected observer failure/cold probe outliers remain explicit.
  No reliable large startup improvement or installed-default promotion;
  source-owned buffered seek/decoder custody remain recommendations, not
  qualified new features. Focused168 Node/four measurement/27 task-manifest
  tests pass. Exact unchanged runtime10/protected stock20/final idle0 audit,
  task/mirror/manifest reconciliation and recoverable raw retirement recorded
  in artifacts/results/WEB-144/. No phone, Pro, VPN, install/restart or release.

- [x] **WEB-143 - Recent ACT/AVG/PEAK network statistics parity.**
  HLS payload intervals and public TS recent-rate observations replace no old
  adaptation semantics; stale/native unknowns are honest, visible PEAK retained.
  Fixed-width/anchored compact metrics, hidden/source/seek/counter/suspension
  resets pass units, eight layouts and six installed host-engine transport/
  ordered-seek rows. Stock232094153/WARf3c7857d, exact package/18served/20stock,
  engines/INI/sitefalse/independent idle0 verify. Scope/measurement boundaries
  and corrected harness failures retained in artifacts/results/WEB-143/.

- [x] **WEB-142 - Port applicable Android startup and seek improvements.**
  Completed2026-12-02 to requested stock232/host Chromium-WebKit scope. Manager
  Web070142/WAR227d6b89, provider072500/JAR1e257499. Actual full-GPU probe dedup
  saves~0.74s in isolated QSV ABBA;3500ms report margin fixes lost2999ms receipts.
  ADAPT-005 memory correction proves1250 retained after healthy paced seek.
  Final six LAN transport rows/24 buffered/out-of-buffer seeks and eight source
  transitions pass; actual HLS seek pictures~1.0–1.2s, HTTP~0.76–1.06s. Cold
  qualification remains, WS fallback is explicit, not universally faster.
  Both800/2000kbps proxy scopes and actual same-PID750->900 encoded output pass
  their recorded boundaries, including initial stalls and one recovered test
  forwarder timeout. Caption/Pause/refill/EOF, full local/affected JS/PWA/DOM,
  exact package/18 served/20 stock/config/engine/idle restoration pass. Shared
  selected-audio Web140 routing is retained, not Android PID semantics copied.
  Physical iPhone/native-Safari/VPN/Windows/vendors and native029/ADAPT-005
  acceptance are not inherited. No publication or Pro change. Exact criteria,
  per-Android017–028 dispositions, failures, clocks, encoded witnesses and
  cleanup references: artifacts/results/WEB-142/RESULT.md and QUALIFICATION.json.

- [x] **WEB-141 - Bounded Linux QSV no-B-frame budget.** Completed2026-12-01
  to host/owned-command scope: manager195033/WARe21f05de, exact package hashes,
  full local suite/12 bounded command cases/platform/vendor/B-frame guards and
  Chromium/WebKit HLS plus requested-WS consumers pass. All16 stages retain
  1920x1080/QSV/one selected AAC and actual advancing frames through selection,
  seek and550->400 reduction. Short startup samples measure~938-962/~732-744kbps
  muxed, not hard video ceilings; steady native rates are separate MIM-QSV-002
  evidence. Cold same-producer HTTP recovery is explicitly labelled, not a WS
  startup PASS; later binary WS is independently observed. No Source scaling,
  Copy/Windows/other-encoder change, physical Safari or publication claim.
  See artifacts/results/WEB-141/RESULT.md. Shared-parent raw retirement pending.

- [x] **WEB-140 - Encode only the selected audio track.** User-requested
  Android AUDIO-007/provider AUDIO-SELECT-001 parity completed2026-12-01 to
  implementation/installed host-browser scope. Audit confirms existing Web
  explicit/default/language and one-map routing for HLS/continuous TS/WS,
  Copy/remux and DVD; preserve working stock/optional-provider paths rather
  than duplicating policy or adding an all-audio encode toggle. New command
  regressions cover source indices versus ordinals, seek/quality/recovery and
  cross-source reset. Actual stock232 Chromium/WebKit HLS/WS all16 stages
  contain exactly one AAC stream and retain source index1/2/2/2 through initial
  playback, explicit second selection,120s seek and1000kbps video reduction.
  All picture samples advance60–68 frames/2s, actual owned WS binary delivery
  is required, and final independent activity0 passes. Corrected harness
  form-prefix/TS-resource/host-auth/inspection issues are documented, not
  playback fixes. Physical Safari/acoustic/all-disc/publication remain outside
  this completion; no Core/native/shared-INI or Web runtime change. Compact
  result owns acceptance and raw retirement; workspace order reviewed583.

- [x] **WP15-002 — Provider-neutral DVD representation.** Completed2026-12-01
  with VCE-026 / DVD-WEB-001: explicit revision5 web-mpegts-v1 public-plugin
  profile, actual H.264/AAC TS -> copy-only HLS using the provider's fixed modern
  packaging-engine capability. Physical audio/SPU maps, NAV-only transformed
  clock, native menus/Copy/off/missing/old/failure recovery and one-shot fenced
  mutations. Chrome/WebKit18 final actual rows each, separate Copy-policy10,
  full host/provider/companion suites and final affected/package/stock checks
  pass. Stock232 Web/FFmpeg145606 and Extension142636; stock20/native/sharedINI
  unchanged, final activity/encoders/snapshots0. Both browser preferences default
  off. Acceptance: telemetry/packets prove the provider path; native fallback
  is explicit and never mislabeled transformed hardware output. Previous
  2026-11-20 boundary was native-only revision4 and genuinely unavailable; that
  history remains in docs/parity/P15_STOCK_CONTRACTS.md and WEB-055 evidence.
  Current contract/evidence: docs/DVD_PROVIDER_CONTRACT.md;
  artifacts/results/WP15-002/RESULT.md. No Core, second encoder, MCP playback
  dependency, Android/175/Pro/Windows change or publication. Physical phone and
  all-disc certification are outside this scoped completion, not fabricated PASS.

### 2026-12-01 - WEB-121 non-phone component; parent remains field-open

Current-asset feedback/source-contract correction and installed Chrome/WebKit
HLS outage qualification complete to the explicit non-phone scope. Parent
WEB-121 is not marked fixed/closed: the historical exact pipe origin remains
unproven. Primary casting-boundary review/22mocked DOM gates complete; native
Safari/receiver rows still require their external inputs. See
artifacts/results/WEB-121/NON_PHONE_2026-12-01.md, NON_PHONE_GATES.json and
NON_PHONE_RETIREMENT.json. New raw/harness screenshots retired recoverably;
original unique unresolved evidence remains. No publication or Android start.

- [x] **WEB-139 - Startup/publication investigation, cache and pressure feedback.**
  Completed2026-12-01 to authorized host-browser scope, following WEB-138's
  slow samples/800kbps rebuffering. Separate source/preparation/probe/spawn/
  publication clocks show seconds in cold hardware probing versus about1s
  publication. Do not retroactively assign a phase to historical5316ms.
  Positive connection lease survives age/source/seek/quality; hardware settings,
  runtime identity/failure/explicit clear/disconnect invalidate it. Bitrate-only
  changes retain it. One unpublished cached-start fresh probe preserves strict/
  fallback/Stop ownership; DVD complete replay and published-byte negatives pass.
  Browser short-underrun window plus linked shared ADAPT-003 pressure history
  fixes proven dropped/forgotten pressure, not a new bandwidth algorithm.
  Stock232 manager122538/WAR2a1ca844 with provider120923/JAR744d8db1 passes
  final Chrome/WebKit2Mbps100ms actual1000->1250/retained seeks and800kbps150ms
  allowed-min250 down to300/stable20-sample tail. Initial adaptation still
  rebuffers; saved500 minimum need not fit800 with audio/mux overhead. Three
  seeks/CEA/Pause/refill/EOF each, two DVD chapter replacements each on final
  reruns, full local/provider suites,6buffer/8PWA rows,76assets/230Java8classes/
  18served/20stock/native+INI/final0 pass. Opt-in restoredfalse. Proxy persistent
  HTTP correction, failed TCP connects and an initial non-repeatable DVD clock
  comparison are retained, not declared production fixes/universal PASS.
  Existing starred observations unchanged. No Pro/175/185, Android code/device,
  physical Safari/VPN or publication. Android010/011/012 task-only order579.
  Full boundaries/evidence/retirement: artifacts/results/WEB-139/RESULT.md,
  GATES.json, CHECKS.json, FINAL_STATE.json and RETIREMENT.json.

- [x] **WEB-138 - Remote-first adaptive startup and seek bitrate.**
  Completed2026-12-01 to authorized constrained host-browser scope, dependency
  ADAPT-002 optional shared policy. Manager104630/WARcba4bec8 on stock232.
  Conservative range-bounded HLS seed and recent healthy same-source seek
  memory preserve saved maximum/Fixed/Copy/DVD/old-provider behavior. Shared
  policy only: no bandwidth estimate, IP inference, second browser algorithm,
  mandatory extra encoder or MCP-dependent playback. Native Open/Seek boundary
  rationale documented.2000kbps/100ms matched actual Chrome/WebKit seek medians
  6280/6300->3628.5/3647ms; same-process1000->1250 and retained1250 seek pass.
  Captions/Pause/refill/EOF, ownership/range/epoch/Apply/strict negatives,
  full non-browser validator,6buffer/8stats UI rows,76assets/229Java8classes,
  18served/20stock/native+INI/final0 pass. Runtime opt-in restoredfalse.
  800kbps stress downshifts/retains750 but still rebuffers; intermittent first-
  segment and feedback delays remain explicitly OPEN in WEB-139. No physical
  VPN/iPhone, Android held-task start, Pro/175, Windows or publication claim.
  Exact metrics/failures/retirement: artifacts/results/WEB-138/{RESULT.md,
  GATES.json,CHECKS.json,FINAL_STATE.json,RETIREMENT.json}.

- [x] **WEB-136 - Cross-transport startup/seek comparison and measured tuning.**
  User2026-12-01: compare beyond HLS/WS with matched source/GPU/bitrate/resolution,
  repeated continuous HTTP TS/WS/HLS and honest native capability; prototype
  fMP4/segment/GOP/probe/loader/startup buffers before adopting measured wins.
  Separate API/producer/application/witness clocks, preserve failures, captions,
  Pause/seek/source custody, adaptation/refill/cleanup. No silent defaults,
  additional encoders or stock replacement; no inferred physical iPhone/WAN/
  Windows. **Closure2026-12-01:** repeated/component distributions and failures
  retained in results/WEB-136/{RESULT.md,METRICS.json}; final052212Z current-build
  HLS/HTTP TS four rows/12 browser seeks pass, final0.32 corrected fMP4 MSE cases
  pass but no consistent latency win; no unsafe probe/GOP/reserve/default cut.
  Cold connection/refill mitigation qualifies separately WEB-137. F01-F08 each
  have Web/Android disposition in docs/STREAMING_LATENCY.md/TRANSPORT-006.

- [x] **WEB-137 - Same-producer HTTP recovery for cold WebSocket connections.**
  Parent WEB-136: a connection does not reach HTTP Upgrade before its deadline
  while GPU producer is ready. Before bytes in each connection epoch, use exact
  authenticated same-producer HTTP; bound connect, preserve source/seek/pause/
  bitrate, lazy refills/decoder/cache, strict refusal and established later
  recovery. Reject stale/protocol/consumer/consumed-connection cases; report
  actual IO/worker and test both engines/three browser seeks/custody/cleanup.
  **Closure2026-12-01:** manager051122/WAR2c9c2026,5 new loader/20 TS/110 playback,
  package/Java/affected4/8/6/10/8 UI gates pass. Actual051534Z full WS protocol and
  051901Z real cold-close HTTP takeover both engines pass CEA/Pause/refill/EOF,
  six browser seeks each, exact nonzero byte witnesses and zero provider
  fallback/cleanup.137.1 later-refill failure is corrected, not rewritten PASS.
  No Core/provider change; Android native Push disposition in TRANSPORT-006.
  Full052525Z non-browser validator ends Validation OK,18served/20stock/final0
  verify. See results/WEB-137/{RESULT.md,GATES.json}; no physical iPhone/publication.

- [x] **WEB-135 - Optional continuous WebSocket media transport.**
  Manager034406/WARb2253529 on stock232 passes actual Chrome/WebKit WS/HLS
  media/three seeks/refill/CEA/Pause/tail, real socket-close HLS recovery,
  actual no-ACK1MiB credit deadline/refusals and independent teardown. Full
  non-browser validator and affected4/8/6/10/8 browser rows pass,18served/20stock
  verify. Six pinned WAR-local libraries only; HLS default/fallback unchanged,
  experimental WS fixed-rate, no Core/host-Jetty/Pro/publication change.
  Corrected packaging/auth/event-pump fixture failures and later WEB-136 timing
  outliers remain explicit in artifacts/results/WEB-135/RESULT.md; no physical
  iPhone/WAN/Android or universal performance claim.

- [x] **WEB-134 (2026-12-01 UTC) - Compact independent statistics and signed
  buffer rate.** Existing graph/info preferences and adjacent icons preserve
  all four combinations and keep controls open. Monospace anchored Health/
  Bitrate/Server columns, compact common units and signed visible-only net rate
  reset on source/seek/recovery/clock changes; no polling/adaptation change.
  Native target/CPU unknown remains unknown. Eight compact/layout rows, six
  buffer/report rows, ten settings rows/eight PWA gates and actual installed
  Chromium/WebKit HLS plus one ordered seek each pass. Manager023940/
  WAR17e981b7,18served assets and stock20 verify; final activity0. Dependency
  MCP-PLUGIN-INSTALL-002 fixes file-only Standard activation false-negative;
  runtime27 loaded/actual job completes, stock20 unchanged. No175/physical
  iPhone/WAN/publication claim. Compact result owns exact scope/retirement.

- [x] **WP17-006 — Publication and upstream deltas.** Create commits/PRs/tags/releases or remote uploads only on explicit user request. Schedule no background monitoring automatically; future upstream reviews record a new pin and delta.
  **Acceptance:** Local ZIP delivery is distinct from approved remote publication; no surprise changes to either repository.
  **Current2026-11-26:** COMPLETE_PUBLISHED_SCOPED. User explicitly authorized the coordinated batch and catalog approval using confirmed admin permissions. Public releases/assets verified; PR132 mergedee824fbb, official generator produces355 exact source manifests/no identifier loss; generated aggregate/checksum publishedcf367959. Keep this stable ID as its own canonical checked ledger row so generated parity/fix mirrors reconcile it. No future releases/monitoring or deferred physical acceptance inferred.
  **Evidence:** https://github.com/opensagetv-vibe/opensagetv-vibe-WebClient-Plugin/releases/tag/v3.3.0; https://github.com/OpenSageTV/sagetv-plugin-repo/pull/132; artifacts/results/PUBLISH-001/RESULT.md.

- [x] **PUBLISH-001 / WP17-006 - Coordinated publication (2026-11-26).**
  Seven related repository updates pushed, pilot/serial exact-head CI passed;
  public Android115, Web3.3.0 beta, FFmpeg0.1.36/MIM0.4.20, MCP0.1.23 and
  optional Extension0.1.29 assets SHA256/tag verified. Eight catalog manifests,
  nine unique public package assets/MD5 validated; official OpenSageTV plugin
  catalog PR132 submitted, generated aggregate untouched, maintainer merge
  initially pending, then merged on explicit admin authorization; official
  catalog/checksum refreshcf367959 published. Android issue4 comment7203809155 posted after public115 and state
  independently OPEN. Preserve original-trigger, HLS drain, native-Safari and
  deferred platform/receiver limits. No device install/restart/Core change or
  unrelated matrix replay. Owning compact RESULT records tests, immutable
  release commits, corrected CI harness, artifact retirement and exact links.
  Workspace suggested order reviewed: remove this publication priority, keep
  independent dependencies and affected-only future matrices unchanged.

- [x] **PUBLISH-001 portable DVD pacing oracle (2026-11-26).** Exact isolated
  Ubuntu24/FFmpeg6 reproduces the old video-only35s fixture entirely consumed
  before output (35s/10,700,800bytes/exit0/waits0), while FFmpeg8 held it.
  875video packets fit the existing1024-packet converter queue; this was not
  evidence of a failed pacing callback. Normal DVD video+AC-3 fixture now
  passes real14.52s hold/refill/FLUSH/Stop on both versions. Keep diagnostic
  context on assertion failure and add the checksum-pinned clean-CI dependency
  contract. No production Java/JS/WAR change or waived check; short video-only
  input may legitimately fit a bounded decoder queue. Workspace order reviewed;
  exact-head CI still precedes Web publication and catalog submission.

- [x] **PUBLISH-001 CI dependency correction (2026-11-26).** First clean Web
  runner passed source/build/generated metadata but stopped at the required
  provider lifecycle test JAR, absent outside reusable DEV. Pin the already
  published FFmpeg0.1.36 ZIP and verify SHA256 before extracting test-only
  classes. No playback/package change, no skipped required gate. Re-run exact
  head CI before Web publication/catalog submission; independent release and
  original field limitations remain unchanged. Workspace order reviewed.

- [x] **WEB-133 - Restore compact settings tabs (2026-11-26).** Six single-row,
  horizontally scrollable tabs; one active panel; Left/Right/Home/End support.
  Remove long static explanations/duplicated selected values, retain dynamic
  errors/status, privacy notice, native pickers and shared Playback/Transport
  Save/Apply. Ten local layout rows, eight usability rows, four entry rows,
  56 mobile-input rows, four runtime-settings rows, eight PWA rows and25
  streaming rows per engine pass. Installed snapshot201843/WAR909573ad passes
  eight desktop/phone-layout rows and independent stats in Chromium/WebKit;
  preferences unchanged, errors0, final activity/provider0. Package75assets/
  225Java8classes,18served/live WAR/stock20 verify. No physical-iPhone/WAN,
  provider/Core/playback change or publication claim. Compact RESULT owns
  evidence; raw completed captures retire recoverably to root deleteme.

- [x] **WEB-132 - Align browser settings, statistics controls and non-live refill with Android.**
  2026-11-26: six inline light-blue collapsible branches, one adjustment selector,
  retained profile keys/Save/Apply/defaults and independent adjacent graph/info
  controls. Earlier completed-source HLS/MSE wake and MPEG-TS80% refill preserve
  live/DVD/unknown/native ownership and existing ceilings. Focused Node/browser/
  package and installed Chromium/WebKit actual HLS + final UI-only checks pass.
  Normal-manager190114/WAR1059fbf0,75assets/225Java8classes/18served/stock20 exact.
  Corrections include portrait grid override and flattened direct Diagnostics.
  Compact result artifacts/results/WEB-132/RESULT.md owns counts/scope; reviewed
  raw files retired recoverably to root deleteme. No new physical iPhone/WAN,
  Android refill PASS, provider/Core edit or publication claim.

- [x] **WEB-131 - Hardware Encoder choices consistent with Android SETTINGS-005.**
  Retain validated native browser paths and per-profile fallback opt-in, align
  labels/choices with Android, preserve defaults and ignored Copy settings.
  Android must negotiate backend intent through MIM rather than infer a Web
  pass. Test common choices and profile preservation in Chrome/WebKit; actual
  available QSV/VAAPI routes require independent Android output/seek evidence.
  Completed2026-11-26: all named Web accelerators align with Android;
  native Web encoding/Auto/Software/Copy/fallback behavior unchanged. Shared
  choices and25DOM/profile rows per Chrome/WebKit pass. Normal manager123221,
  75assets/225Java8classes/18served matches, stock20 preserved. Android independently
  passes QSV/VAAPI Direct/HLS4routes/8seeks/2FF,12provider output/seek/quality
  rows, HDMI and2AMF refusals,210prefs/CC/power restored, final activity/provider0.
  See artifacts/results/WEB-131/RESULT.md and linked Android compact reports.
  No new phone/all-vendor/Windows/publication claim; WEB-127 unchanged.

- [x] **WEB-130 - Compact diagnostic bars (2026-11-25).** Limit the graph group
  to22rem and each bar to7rem/112px wide by0.4rem/6.4px thick; tighten row gaps
  while retaining labels, values and accessible meter descriptions. Actual
  Chrome/WebKit desktop/landscape/portrait geometry and affected PWA tests pass.
  Normal manager020715/WAR971c654d is installed on stock232;75assets/225Java8
  classes,18served assets and live WAR match. CSS/SW127.2 invalidates old cache.
  Guarded restart observes0recording/UI/client before/after and stock20 intact.
  See WEB-127 results for the separate adaptive-policy investigation.

- [x] **WEB-128 - Add visual diagnostic bars (2026-11-25).** Stats overlay and
  Diagnostics share existing snapshots for browser reserve, published server
  reserve and video target/range. Unknown stays unavailable, not zero; no
  fabricated browser CPU/GPU/bandwidth. Chromium/WebKit desktop/landscape/
  portrait tests pass, including synchronous synthetic-bar snapshots rather
  than a race with the normal stats callback. Installed normal-manager011413/
  WAR533293e5 and served assets match; no new physical-phone claim.
- [x] **WEB-129 - STV client only (2026-11-25).** index/client legacy bookmarks
  redirect to MiniClient preserving query/hash. Legacy/Wasm navigation and
  pre-cache removed; historical source retained, not offered as a player.
  Both-engine entry/settings/geometry/PWA/reload checks, exact75assets/225Java8
  classes/package/deployed WAR/18served assets pass. Existing settings/PWA and
  stock Core preserved. No publication or unrelated playback-matrix replay.

- [x] **WEB-126 - Mobile landscape reference and X-menu force refresh.**
  Completed2026-11-24: Gear/Help/Keyboard/Live/transport/Info/Menu/Home align
  with D-pad middle, Back below Home; narrow utility wrapping keeps44px
  targets. Portrait/desktop retain their layouts. Force refresh webpage is an
  X-menu button, not an icon; shared App reload preserves settings, confirmation,
  Cancel/default focus and three-button arrow/Tab/gamepad ownership. Both-engine
  landscape8/safe-area rows, Watch-live80/mobile56/portrait6/exit8/reload2/PWA8
  gates pass. Normal manager224732 installs exact WARc6b7808c; actual both-engine
  desktop/landscape/portrait and X-menu reload pass.75assets/224Java8classes/
  18served/live WAR/stock20 match. Packaging corrects Windows-only0.1.35 floor
  on Linux; Linux0.1.32 and Windows0.1.35 remain explicit. Only Web updated;
  no transcoder/Core/server restart, physical iPhone or publication. See RESULT.

- [x] **WEB-125 - Desktop Watch live before the leftmost skip icon.**
  Completed by normal-manager224732 alongside WEB-126. Existing bound Live
  sits directly left of Skip back (bar-and-arrow); breakpoint restoration,
  single-source click/disabled behavior and actual Chromium/WebKit desktop
  geometry pass. Original local125.1 evidence retained;126.1 supersedes phone
  left-of-gear layout only, portrait unchanged. See WEB-125/RESULT.md and
  WEB-126/RESULT.md. Earlier recording guard was respected until actual idle.

- [x] **MIM-WIN-001 dependency - Windows185 Web consumer.** Completed2026-11-24
  via normal manager, Web3.3.0/WAR9c4cecb7 with FFmpeg0.1.35/MIM0.4.20/MCP22
  on stock185/Java8u441. Failed-before7-case Windows URL regression fixes the
  plugin-owned OPENURL parser, not Core/auth. Affected Java8/DiscSource/native
  seek/DVD and both DOM-engine suites/package75assets/224classes pass.
  Actual completed recording/DVD and isolated public-HLS decoderEOF/clear
  pass; native terminal Pause remains separately limited. Growing71037
  Chromium194358Z and WebKit195039Z/Software,195152Z/Auto pass decoded frames,
  new-producer10s seek, Pause/Play/Stop and owned UI cleanup. Earlier WebKit
 194522Z is an interrupted hung media inspection after a real QSV device
  failure; its raw failure:null is a harness interruption defect, NOT PASS.
  Four independent file and four Java8 raw-pipe QSV comparisons pass; no exact
  cause/additional speculative driver patch. Final185/232 idle, encoders/
  claims0,37stock files/INI unchanged, task recording cancelled/tuner released.
  Runtime MIM-WIN-001 RESULT/CONSUMER_SUMMARY/FINAL_STATE own compact evidence.
  No physical phone, universal GPU, in-place Windows rate or publication claim.

- [x] **WEB-124 - Shared single-process QSV adaptation and settings test.**
  Depends on FFmpeg REMOTE-004/RATE-TEST-001 and runtime MIM-RATE-001. Explicit
  default-off setting, optional negotiated provider, absolute request identity,
  same-source/producer fencing and confirmed application without seek/rebind.
  Use real delivery timings and reserve trend, fast/slow EWMA, sustained pressure,
  conservative recovery and immutable user ceiling; no rendition ladder. Native
  Safari without trustworthy segment timing must abstain, not guess bandwidth.
  Settings buttons run/read the provider's synthetic bitrate self-test and
  clearly report missing/older/unsupported/busy providers. Preserve ordinary
  playback and legacy handoff when never negotiated; an ambiguous mutation must
  not blindly replay or invent the applied target. Focused Java/JS/browser/API
  and actual stock232 checks pending; no phone/vendor/publication claim.

  **Completion (supersedes earlier pending checkpoints):** Completed2026-11-24 to available stock-Linux scope. Actual Chromium/WebKit same-QSV PID/start/GPU/source, measured down/up and decoded continuity PASS; shared settings test and full affected local Java/JS/browser/package gates PASS. Exact snapshot022051/WAR8363371e,75assets/224Java8classes/18served verified. Native Safari timing abstains; Windows/NVENC/new phone/VPN/classic QSV remain unqualified. Original backendauto/sitefalse restored. RESULT.md/QUALIFICATION.json retain scope; publication held.

- [x] **WEB-122 - Watch live icon and landscape placement (2026-11-23).**
  Accessible broadcast/live icon immediately left of the phone-landscape gear;
  portrait has separate44px Watch live and Cast video cells. One authoritative
  node/listener survives rotations, source-owned one-shot Go Live and disabled
  states remain intact. Source DOM40 failed-before/after, picker DOM22 mocked,
  mobile56 and actual PWA8 checks pass in Chromium/WebKit. Normal manager
  installs3.3.0.20261123.032112/WARdaa7ca2c; exact75assets/223Java8classes,
  18served assets/live WAR/stock20 verify. Both installed host engines confirm
  landscape placement and portrait disabled-without-video; no phone/receiver
  PASS, source capture or restart. WEB-123 retains cross-receiver qualification.
  Evidence artifacts/results/WEB-122/RESULT.md; no publication or Core/provider change.

- [x] **WEB-120 — Keep native live playback on the requested recording segment.**
  2026-11-22: iPhone/VPN replay report; bridge OPENURL discarded the authorized
  later segment and always reopened zero. Native input now remains one exact
  segment with relative clock/EOF; stock Core owns subsequent continuation.
  Growing duration is not frozen/clamped. Near-live requests beyond observed
  PTS use a bounded proven-tail preroll; ordinary/history/library seeks retain
  their exact policy. Source-scoped long-press Watch live uses public stock
  Seek/Play, not Record/retune/MCP/Client Extension.49 unit checks, CPU tail
  reproduction, EOF33/seek26/wire, core/playback99,24 live-button DOM and56
  mobile rows pass. Actual stock232/Chromium football99487 segment0→1/sustained
  pictures/Watch live→current growing15 pass with QSV. Installed manager195253,
  WAR4e2292be;15 served assets/72 package assets/221 Java8 classes/stock20 pass.
  New physical iPhone/VPN confirmation is not claimed. No Core/provider change,
  restart or publication. Result: artifacts/results/WEB-120/RESULT.md. Corrected
  raw runs/captures are retired recoverably per that report, not retained forever.

- [x] **WP15-001 — Extension capability negotiation (2026-11-20 stock alternative).**
  **Status:** COMPLETE_STOCK_ALTERNATIVE.
  Original goal: negotiate only functional DVD_DISC_* / VIDEO_PLAYBACK_RATE
  names, safe unknown GET/SET, no substitute VIBE_* aliases.
  **Acceptance:** A stock peer ignores/does not offer the extension and retains
  its proven native path; an extended peer reports actual negotiated features.
  **Result:** Current-load optional public companion revision4/web-mpegps-v1
  is verified, not private modified-Core negotiation. Unsupported GETs empty;
  private DVD/metadata/rate-property SETs now reject instead of false success.
 17 production contract assertions, actual TCP GET/SET/startup/input gate and
 11 absent/old/stale/slow companion checks pass. Installed WebKit152008 and
  Chromium152122 each10 actual optional/native DVD rows pass, cleanup[].
  **Evidence:** docs/parity/P15_STOCK_CONTRACTS.md;
  artifacts/results/WP15-001/RESULT.md; tests/P15StockContractsSmoke.java.
- [x] **WP15-003 — Skip menus/previews and hybrid policy (2026-11-20 stock alternative).**
  **Status:** COMPLETE_STOCK_ALTERNATIVE.
  Original goal: optional client-requested menu/preview skipping and hybrid
  transition; no Sage.jar patch or global transcoder setting changes.
  **Acceptance:** Unsupported stock options are hidden/disabled with a reason;
  authored native navigation remains available.
  **Result:** Existing optional Start feature/Resume actions reuse the actual
  owned navigator; administrator menu/preview policies remain in its plugin.
  Private hybrid/transformed controls are not exposed or falsely negotiated.
  Both installed host engines prove Start feature/title/chapter/menu return
  and native fallback with exact hook/options/profile restoration. Existing
  WEB055/064 authored/preview/default policy evidence remains scoped.
  **Evidence:** docs/parity/P15_STOCK_CONTRACTS.md;
  artifacts/results/WP15-001/RESULT.md; artifacts/results/WEB-055/BROWSER_ACCEPTANCE.md.
- [x] **WP15-004 — Negotiate richer metadata/rate safely (2026-11-20 stock alternative).**
  **Status:** COMPLETE_STOCK_ALTERNATIVE.
  Original goal: consume metadata/rates only with actual support, retaining
  public controls and ordinary stock FF/REW/skip behavior.
  **Acceptance:** Loss or absence of an extension cannot break local playback,
  controls or caption ownership.
  **Result:** Removed false MEDIA_STATE_URL advertisement; existing public
  completed/growing snapshots, source/probe bounds and presentation ownership
  stay intact. Actual media command/browser forward0.5–2x retained, not private
  metadata, hardware STC, reverse, frame-step or decoded256x claims. P12 policy8
  and both-engine24 DOM/settings/rate checks pass; native fallback remains
  independently visible with the optional provider unselected.
  **Evidence:** docs/parity/P15_STOCK_CONTRACTS.md;
  artifacts/results/WP15-001/RESULT.md; tests/P12AudioPolicySmoke.java.
- [x] **WP15-005 — Separate release and rollback (2026-11-20 stock alternative).**
  **Status:** COMPLETE_STOCK_ALTERNATIVE.
  Original goal: keep any approved Core/provider artifact separate, with exact
  compatibility/reversal instructions; never silently include it in the WAR.
  **Acceptance:** The stock package works with original Sage.jar and external
  MIM/FFmpeg; optional dependencies do not block stock parity sign-off.
  **Result:** No Core/provider release is approved or created. Strengthened
  package guard rejects Core shadows/natives and duplicated optional providers.
  Exact195-input/14-command clean WAR/package rebuild, Java8 classes, metadata,
  installed bytes and stock20 hashes pass. P17 publication stays separate and
  pending; user-removed original3.2.4 rollback is not a PASS.
  **Evidence:** artifacts/results/WP15-001/RESULT.md;
  docs/parity/P15_STOCK_CONTRACTS.md; scripts/verify-mobile-package.py.

- [x] **WEB-119 — First-class non-repeatable observation markers (2026-11-20).**
  User-requested `[*]` dispositions now remain separate from completed,
  removed and active work in the task mirror, fix ledger and workspace audit.
  Phase labels no longer imply closure from moved child checkoffs. Original
  failure evidence is retained, not relabeled fixed. Windows/Linux62 affected
  parser tests passed before the later P15 additions; no playback change for
  this maintenance. Parent WEB115/WP16-003/004; reopening requires recurrence.

- [x] **WEB-118 — Consistent parity-verifier waiver and manifest policy (2026-11-20).**
  The final audit exposed two tooling-only false failures: its old WP parser
  omitted explicit user-removed `[-]` tasks, and its raw-text hash disagreed
  with the current source manifest's UTF-8 CRLF normalization. Reuse the
  authoritative source digest only for source-manifest checks; binary WAR and
  evidence hashes remain byte-exact. Require explicit REMOVED_USER_REQUEST
  in canonical text and mirror, never convert removal into PASS.27 P01 tool
  tests including four new regressions and9 task-index tests pass on native
  Windows and DEV Linux; canonical
  mirror reconciliation reports no changes. No acceptance/checkbox, original
  failure evidence, runtime, server or publication change.

### Tests removed by user request2026-11-20 (not passed)

- [-] **WEB-107 - Original84256 full-input encode-stall replay.**
  **Status:** REMOVED_USER_REQUEST. Original1279502996B source is absent; the
  18.8MB prefix cannot certify the late stall. No further source search/replay
  required. Preserve existing diagnostics; no repaired-defect claim.
- [-] **WP05-005 — Stock-server authority fallback.**
  **Status:** REMOVED_USER_REQUEST. Remaining actual property-present
  VIDEO_CC_STATE peer test waived. Real property-absent stock legacy callback/
  CC/seek/Off and peer vectors retain their existing scoped passes. Ordinary
  DVB remains independent; no fabricated peer/Core patch. Existing evidence:
  docs/parity/p05/REPORT.md, VALIDATION.md and FIELD_ACCEPTANCE.md.
- [-] **WP12-007 — A/V calibration and regression.**
  **Status:** REMOVED_USER_REQUEST. Remaining receiver/ARC/speaker acoustic
  measurement waived. Existing calibration implementation, electrical HDMI
  measurements and restoration evidence remain valid in their actual scopes;
  no acoustic certification. Evidence: docs/parity/p12/REPORT.md, VALIDATION.md
  and FIELD_ACCEPTANCE.md; WEB023/IPHONE_2026-11-20.md.
- [-] **WP17-004 — Preserve upgrade and rollback.**
  **Status:** REMOVED_USER_REQUEST. Original3.2.4 WAR downgrade/rollback test
  waived; do not search again or require the missing package. Already observed
  profile/identity/external-engine preservation remains valid. Historical
  rollback is untested, not PASS. Existing search/hashes remain in
  artifacts/results/WP17-004/BASELINE_SEARCH.md.
- Physical gamepad sub-gate of WEB-021/023: REMOVED_USER_REQUEST. No controller
  purchase/pairing required; existing implementation/vector results retained,
  no physical gamepad certification. Broader parents retain unrelated scope.

### Completed gates

- [x] **TASK-RECONCILE-001 - Workspace and provider task reconciliation
  (2026-11-20).** Replace mixed workspace history/current queue with one
  scoped index and retain the complete historical file under workspace
  artifacts/results/TASK-RECONCILE-001. Reconcile eight stale owning FFmpeg/
  MIM/Extension dependency entries from actual existing evidence. No runtime,
  installed bytes or physical tests changed. Read-only audit:15 canonical
  owners/22 local links/two genuine original-defect rows;8 regression tests
  and existing9 task/8 fix-mirror tests pass. Optional/Core, deferred platform,
  user/licensing and external aggregation/publication boundaries stay explicit.
  Original WEB115/DVD and WP16-003 failures remain open; no false closure.
  Workspace RESULT.md records exact evidence and validation; workflow updated
  to maintain current summaries in place instead of prepending checkpoints.

- [x] **WEB-023 - Physical mobile/browser acceptance (2026-11-20).**
  Final operator-confirmed cellular/VPN route passes actual HDMI/ESP32 BLE
  menu redraw, native recording/CEA/seek/fullscreen/EOF, explicit paused-source
  Resume with180new frames/6s and electrical audio, authored DVD Select and
  chapter replacement179newframes/5.973s. Five focused capture-helper guards
  pass. Combine with existing actual phone login/PWA/layout/portrait/landscape/
  Share/Files/background/reconnect/calibration/quality/input/DVD results, not
  desktop emulation. No receiver/finger/gamepad/forced-bandwidth/full-GPU or
  HTTP-secure capability claim; removed/unsupported rows remain labeled.
  Original203329/024848Z defects remain unresolved in their owning tasks.
  Compact artifacts/results/WEB-023/CELLULAR_VPN_2026-11-20.md and existing
  IPHONE_2026-11-20.md/CONTINUATION_2026-11-20.md; no runtime/Core/publication.

- [x] **WP16-007 — User acceptance and issue disposition (2026-11-20).**
  **Status:** COMPLETE_DISPOSITION_NOT_ALL_FIXED. The original criterion allows
  rows to be explicitly signed off OR listed unresolved. Current actual stock
  Teletext/DVB/CEA/interactive-DVD scopes and user-confirmed layout/motion fixes
  retain their dated passes. Original203329 caption-tail,024848Z chapter-start
  and bridge031 missing-HID causes stay unresolved with preserved evidence;
  physical final VPN remains WEB023. Five equipment/source tests removed by
  user, not passed. FINAL_SCOPE_2026-11-20.md and
  artifacts/results/WEB-023/CONTINUATION_2026-11-20.md give explicit disposition.
  No GitHub issue closed, blanket fix claim or publication implied.

- [x] **WEB-020 - Full current Android feature reconciliation (2026-11-20).**
 269-entry Android0.5.115 source/preference audit has zero drift. Each feature
  has a supported HTML5 adaptation or explicit browser/platform limitation;
  production stock caption, growing/resume, calibration, input, diagnostics
  and DVD proof are linked in CURRENT_FEATURE_MATRIX.md and
  FINAL_SCOPE_2026-11-20.md. Inventory/disposition complete, not universal
  physical parity; WEB115/DVD and WP16-003 original failures remain open.
- [x] **WEB-021 - Portable gaps from current-feature reconciliation (2026-11-20).**
  Parent WEB020. Calibration/filter/gamepad-policy and portable stock DVD
  Time Scroll/held chapters/search/active Apply implemented and scoped in
  FINAL_SCOPE_2026-11-20.md. WEB055/108/113/117 qualify desktop and physical
  phone paths; removed equipment tests are not PASS. Native high-rate/reverse/
  frame-step stays unavailable, with actual portable search as the equivalent.
  Fresh23input/99playback/20experience/11field-contract checks pass. No runtime
  patch, Core change or unqualified hardware/physical-finger claim.
- [x] **WP16-002 — Real browser delivery matrix (2026-11-20).**
  **Status:** COMPLETE_SCOPED_WITH_LIMITATIONS. Actual vendor cold/warm HLS/
  TS MSE in Chromium/WebKit, real Chromium hidden/restore, same-producer
  permitted native-rejection fallback and separate actual Safari native proof.
  Linux WebKit native HLS unsupported and hidden state unobservable on that
  backend, explicitly UNAVAILABLE, never PASS. This meets the original
  supported-or-explicit-unavailable acceptance criterion. Physical VPN remains
  WEB023. Evidence: FINAL_SCOPE_2026-11-20.md, WP16-002/RESULT.md and
  WEB109/RESULT.md under artifacts/results; existing scopes preserved.
- [x] **WP16-006 — Long-run and stress matrix (2026-11-20).**
  **Status:** COMPLETE_BOUNDED_SCOPE. User removed multi-hour tests. Actual
 600.032s/17,977newframes/zero recovery/21resource samples, isolated real
  disk-pressure22checks, multi-client OWN-01/WEB106, affected117 search/Apply/
  chapter/Stop and105s still lifecycle satisfy the bounded scope. Exact prior
  build evidence retained and reused by impact; no new long soak or global
  disk pressure. Original query/decoder failures remain unclassified in their
  owning records, not retrospectively fixed. FINAL_SCOPE_2026-11-20.md links
  SUSTAINED.md, OWN-01.md and WEB102/106/117 results and explicit limitations.

- [x] **WEB-117 — DVD fullscreen/remote search ownership (2026-11-20).**
  Parent WEB021/023/014. Actual050836 public SageMC fullscreen OSD retained
  old175x80.5CSS preview; qualified browser override preserves native bounds/
  menu return and rejects native viewport/stale/unknown/popups/recordings.
  Actual053158 remote Enter canceled search before every FF/RW click; local
  overlay focus now preserves current search without leaking DVD keys behind
  UI. Real context/editable/modal/source retirement still cancels. Client-only,
  no Core/production MCP/companion requirement. Normal manager053814/WAR9b4c4718/
  main117.2/input117.1/SW117.2 live15assets exact; input23/transport42/mobile56/
  special-key26/clean191input7commands/package72assets220Java8/metadata3 pass.
  Actual iPhone search054240 PASS4, Apply054358 PASS2/700k480pQSV/eight settled
  seconds/exact defaults restore, normal ZIP054646 PASS2/hash/live bounded
  element/no URL. Installed actual WebKit+Chromium × stock STV+SageMC four
  fields PASS14rows/real Enter/no-rebuild/accept/new pictures/Play cancel/
  original STV and profile cleanup. Independent final stock20/no encoders/
  zero recordings/UI/clients pass. Compact WEB117/RESULT.md and reviewed
  recoverable raw retirement. Not256x/reverse/finger/WAN/acoustic/all-disc
  certification; separate original WEB115024848Z remains unresolved.

- [x] **WEB-105 (2026-11-20 actual iPhone shared-experience acceptance).**
  Parent WEB023 scope. Normal-manager035714/current116.1 actual Native HLS,
  trusted BLE recommendation700/900 after real61.515s cooldown, actual new
  frames/captions/presented acknowledgements/full QSV D/F/E pass044942(PASS3).
  Separate045129(PASS3) withholds only candidate receipt, verifies waiting-for-
  presentation, one explicit abort/original producer/new pictures/captions.
  Exact current raw defaults/configured state/observers restore, cleanup[].
  Prior actual shared preview192x108/4655B/no seek retains dated proof.
  BRIDGE032 corrects host reusable-lease sequence,19field/22BLE guards; no
  firmware/Core change. First resumed CAS finds no old observer and current
  profile not borrowed, preserves user defaults; historical223249 interrupted
  receipt remains unknown, not retroactively fabricated. Compact WEB105/RESULT
  owns scope; no measured WAN/finger/acoustic/publication/3h claim. Continue
  affected phone tasks with firmware keeper ON60s, VPN last.

- [x] **WEB-116 (2026-11-20 passive normal-report evidence).** Dependency of
  WEB115 completed: exact element readiness/network/actual pause/seeking/raster,
  bounded16 buffered/seekable/played ranges and optional frame-quality counters
  in the existing normal snapshot/ZIP. No URL/caption payload/decoder guess or
  playback mutation.99 controller/22 support/profile/11DVD DOM per engine pass;
  Git-less190input/6command exact WAR,72assets/220Java8/metadata3 verified.
  Normal manager035714 Done-OK, live WAR9e1c9a24/15served match. Actual installed
  WebKit040328 and Chromium040502 chapter/new pictures/normal ZIP/hash/element
  exports pass, exact own UI cleanup. Intentional diagnostic harness exception
  is labeled, not a real failure/recovery PASS. Original024848Z remains WEB115.
  Compact artifacts/results/WEB-116/RESULT.md and cleanup journal own evidence.
  No phone/Core/restart/publication or unrelated matrix replay.

- [x] **WEB-114 - Investigate intermittent pre-search DVD chapter startup.**
  Child WEB014/WP16-004, bounded investigation/tooling scope only. Actual
  matched QSV/SageMC/WebKit+Chromium isolated native chapter transitions/new
  source/4s moving pictures/settings/cleanup pass; normal real diagnostic
  export self-test captures producer/browser/ZIP before Stop. Client/owning
  DVD startup code and bounded host logs reviewed; no demonstrated cause or
  speculative patch. Original024848Z failure does not recur in four later
  WebKit transitions; remains unresolved under parent, unique raw retained.
  Not a repaired-defect/physical phone/all-disc claim. Evidence:
  artifacts/results/WEB-114/RESULT.md. Installed runtime unchanged024257.

- [x] **WEB-113 - Portable DVD transport search without unsafe trick decoding.**
  Child WEB021. FF/RW uses public stock Time Scroll, ordered source-owned
  Play/arm/move batches; repeats preserve converter, Select accepts once,
  Play/Back cancels. Fix actual stock-STV OSD-only paint heuristic disabling
  fresh DVD-feature ownership; menu/popup/stale/ordinary/source guards remain.
  Input21/transport DOM26/special-key26/touch/mobile56/DVD11each engine pass.
  Normal-manager024257/WAR7eaa0e32, exact191input/7command clean build/package/
  live15assets pass. Actual installed Chromium+WebKit × stock STV+SageMC all
  four fields pass selection/accept/new pictures/title clock/cancel/profiles/
  cleanup. QSV encode only, stage1; not256x/native reverse/phone/all-disc proof.
  Separate024848Z pre-search chapter stall stays under WEB014/WP16-004, not
  silently fixed. Evidence: artifacts/results/WEB-113/RESULT.md; raw unique
  failure retained, completed/corrected artifacts retire with compact results.
  No Core/restart/.175/Windows/phone/publication.

- [x] **WEB-112 - Portable special-key mapping completion.** Child WEB020/021.
  Adds Search/Delete actions and9standard DOM key names to the actual editor,
  all new defaults inert; existing Backspace=Back unchanged. Explicit mappings
  normalize/inherit/disable normally, not Android numeric-code emulation.
  Both engines26production-DOM assertions (synthetic transport),18portable input
  groups and56existing mobile-control assertions pass. Exact191input/6command
  Git-less rebuild,72assets/220Java8/package/metadata pass. Installed by normal
  manager3.3.0.20261120.013627/WAR49d57d87;15served assets match, manager Done-OK,
  original SageMC restored and independent native retirement4.953s/zeroactivity.
  No real recording Delete, physical remote/phone claim, Core/restart/publication.
  Evidence: artifacts/results/WEB-112/RESULT.md. High-scan/equipment scope separate.

- [x] **WEB-111 - Focused desktop caption-tail failure comparison.** Child
  WP16-003/006; real stock232/hls.js WebKit and Chromium pass one48/5/60s seek
  sequence each with new source/pictures, actual EOF/zero DVB pixels, zero
  recoveries and unchanged profiles/Off restoration/cleanup[]. Failure capture
  retains current buffer/player/producer BEFORE Stop. This is desktop MSE,
  not native Safari; unique old203329 remains unclassified, not fixed by PASS.
  Evidence: artifacts/results/WEB-111/RESULT.md. No production/phone/Core change.

- [x] **WEB-110 - Investigate native-only angle failure against optional owner.**
  Child WEB014/WP16-004; completed diagnostic comparison2026-11-20.
  Current WebKit native angle remains1 despite moving video; exact pinned
  upstream9.2.17 JAR213 dispatch is no-op/false, verified read-only with5guards.
  Existing optional navigator passes new pictures/red-green-blue-red and
  angle1/2/3/1; exact options/hook restored, cleanup[]. No browser-side retry,
  fake angle, Core patch or compulsory extension. Native-only angle unavailable,
  not a native PASS or cause proof for every historical picture timeout.
  Evidence: artifacts/results/WEB-110/RESULT.md. Other DVD scope stays separate.

- [x] **WEB-109 - Real Linux WebKit background visibility investigation.**
  Child WP16-002; diagnostic scope complete2026-11-20, NOT hidden-media PASS.
  Owned headed WebKit/Xvfb/Openbox window actually minimizes (native visible
  window query confirms), but document remains visible/hidden=false. Restore
  succeeds; no browser/WM/display remains. No synthetic property/protocol
  visibility override, phone/server/network access or production change.
  Hidden-media recovery is unavailable on this backend; parent remains partial
  rather than fabricating PASS. A different observable backend is required.
  Initial test-only environment/xprop assumptions corrected; no package install.
  Evidence: artifacts/results/WEB-109/RESULT.md. Existing Chrome hidden and
  both-engine cold/warm evidence unchanged; no unrelated matrix/3h test.

- [x] **WEB-108 - Stock-DVD active profile reconfiguration without phone.**
  Child WEB021; completed bounded Linux/desktop scope2026-11-20. First prove
  public stock DVD Seek as source-generation boundary after a next-profile Save,
  then implement explicit Apply via exact UI/file/title/modal/rate/HLS/native
  generation guards and public raw title clock. No ordinary-file byte input,
  Core change, phone operation or MCP/Companion production dependency.
  Normal-manager005411/WAR3867eaf2 installed; exact193input clean rebuild,
  220Java8/72assets/15served/stock20 and selected local gates pass. Four actual
  production cases pass playing/paused in both engines, actual700k/encoded480p,
  new moving frames/eight-second clock, exact profile/storage/cleanup. QSV case
  uses GPU encode with software decode/filter fallback, not full-GPU claim.
  Native paused source processing waits for Resume; no forced Play. Browser
  time1ms ignored in favor of native clock. Harness corrections and two minimal
  unclassified setup/observer receipts stay explicit in compact RESULT.md.
  Broader DVD scan/all-disc/physical/Windows scope remains with parent tasks.
  Evidence: artifacts/results/WEB-108/RESULT.md; docs/parity/DVD_PROFILE_APPLY.md.

- [x] **WEB-097 - Default HLS live1080i startup fallback.** During the physical
  phone growing-recording gate, the older unparameterized public HLS path for
  new WTTW11.1 capture repeatedly reaches its15s hardware-startup timeout and
  falls back; ABC7progressive capture had native pictures. Preserve bounded
  exact owned input and compare default versus production per-client settings
  after phone acceptance. Distinguish transient killed-producer ENDLIST during
  fallback from an actually ready new producer. Investigate client readiness
  first; any bounded owning-plugin correction must leave stock Core untouched.
  Current software fallback is NOT full-GPU qualification or proof of root cause.
  Phone-first user priority remains; no unrelated matrix restart.
  **1734Z isolated before/after:** exact owned WTTW20s raw prefix is fed once
  with stdin held open22s. Captured default QSV command publishes no playlist
  before EOF and produces one20.187s segment; adding only forced_idr=1 yields
  first playlist1.718s and3.003s segments. New command regression fails before
  correction/passes after46checks. Default public-HLS builder now applies the
  same QSV IDR contract already used by StreamCommand; other encoders, Copy,
  TS and DVD queues unchanged. Package/normal manager/WTTW natural test next.
  CBS2.1 natural completion172133 passes494.231s source/14708actual phone
  frames/clean ENDLIST+Stop+owned media removal on MIM0.4.14; software fallback
  explicit, not full-GPU or original-stall-cause proof.
  **Natural-end failure1230Z:** real file84256 completed1305740ms/1,279,502,996B,
  but default producer d3280903 stopped consuming at1,262,757,048B/HLS1236.001s,
  still advertised activeRecording=true/noENDLIST. Public Stop blocked. Exact
  MCP JVM trace123311Z: feeder296 owns ProcessPipeOutputStream in writeBytes;
  Jetty59 blocks in Process.destroy→stdin.close/flush. Client cannot release
  that server OS pipe through stock playback events. Existing FFmpeg plugin
  OwnedProcessStop already solves this class of stop; reuse/share rather than
  duplicate its private implementation. Investigate original stall separately
  from the proven cleanup deadlock. Exact owned7468/7474 tree released123839Z
  after executable/UID99/parent/session/start-identity guards, no Stop replay;
  independent0encoders/recordings and20protected stock hashes then verified.
  Raw file and bounded20s prefix preserved for active investigation; overall
  recording-completion gate remains FAILED, not a sustained-PASS substitution.
  Linked FFmpeg **MIM-PROC-001** now exposes a protocol1 Process-only
  facade over that existing stop utility; independent Java8-target blocked
  duplex/unrelated-process tests pass. Web optional bridge/local smoke passes
  bounded incomplete-stop refusal with ownership retained. Integration into
  HlsSessionManager now uses it locally with retained-owner admission guards;
  affected real duplex/DVD/HLS/growing/quality/recovery tests pass. FFmpeg0.1.26
  installed through normal manager, one independently idle guarded restart;
  153248Z verifies JARc234b3d8, stock20, unchanged INI and engines/MIM0.4.13.
  Web consumer154016/WAR63184ec8 now installed through normal manager; actual
  health protocol1 available, clean194inputs+test provider/12commands pass.
  Completed original default1080i fullQSV startup6.359s/Stop62ms passes, not
  growing-source proof. A second comparison mistakenly supplied ignored HLS
  options and is only another default run, NOT a phone-profile qualification.
  Natural recording/growing fallback and original stall still require physical
  completion investigation. No Core change.
  **Completion2026-11-20 UTC:** Proven default-QSV startup/owned shutdown
  requirements and affected natural full-GPU completion are qualified by
  artifacts/results/WEB-097/RUNTIME_ACCEPTANCE.md (194346 natural960s PASS).
  Earlier planned/running notes above are historical. This does not establish
  the cause of the original84256 encode stall: that exact missing-tail case
  remains explicitly open as WEB-107, with original diagnostic/prefix retained.

- [x] **WEB-106 - Non-disruptive multi-client field admission (2026-11-19/20 UTC).**
  Parent WP11-008/WP16-006. Known co-tenants accepted, unknown counts rejected,
  explicit isolated-resource scope stays strict; restart guards unchanged.
  Actual Chromium/WebKit two existing native clients + one20s public-HLS
  consumer each PASS, same existing producers/profiles survive owned Stop.
  OWN-01 four actual seek/Stop/caption-isolation rows also pass.8policy/CLI,
  11field/13phone safety contracts PASS; compact WEB-106/RESULT.md.
  Multi-hour CLI now refuses; user removed that requirement. No phone action.

- [x] **WP11-008 — Long-run and changeover gate (2026-11-20 UTC).**
  P11/P16 parent context retained. Exercise a3h+/5.5h-class source with bounded
  late seek/reserve/control tests, genuine growth/completion and source changes.
  **Acceptance:** Timeline/OSD clears normally, reserve refills, no clock drift
  loop or orphan work occurs. User2026-11-19 excludes multi-hour elapsed tests.
  Historical r14 source-unavailable/awaiting-field status is superseded:
  complete573record inventory finds original1444/14.218GB/19800.078s. Actual
  HLS host fields pass10%/3h/5h/back30s/tail and120s-at5h both engines;
  WP16-006/SUSTAINED.md records600.032s/17977newframes/0recoveries/regressions.
  WEB097/RUNTIME_ACCEPTANCE.md records WTTW960.893s natural growth/completion,
  full D/F/E/28640native frames/ENDLIST/cleanup; WEB098 records real live handoff.
  New Chromium000131/WebKit000245 generated20905->84231->20905 changeovers
  pass2each, actual new pictures/native clock difference-189/-194 and-469/-474ms,
  old captions/producers retire and profiles/Stop remain exact. No phone used.
  Evidence: artifacts/results/WP11-008/RESULT.md and SOURCE_CHANGEOVER.md,
  tests/HlsRuntimeSmoke.java, test-miniclient-playback.js and
  docs/parity/p11/FIELD_ACCEPTANCE.md. Missing original tail/native intermittent
  failures and broader P16 matrices remain explicit, not silently cured.

- [x] **WEB-104 - Explicit per-session public HLS profiles (2026-11-19).**
  Legacy unmarked requests unchanged, opt-in validated StreamOptions and HLS
  delivery.12profile/46hardware/10HLS/19stream/34architecture checks, exact
  package/clean192inputs8commands and normal-manager221217 verified. Actual
  native iPhone twice20s1000kbps/852x480/fullQSV, host Chromium223918 and
  WebKit22531420s480p, zero recovery/regression, original defaults/watch state
  and teardown pass. Host harness visible-video/backend correction recorded
  separately; no Core/INI/engine/storage-limit change or elapsed3h claim.
  Compact artifacts/results/WEB-104/RESULT.md; parent WEB023/WP11/WP16 separate.

- [x] **WEB-103 - Original MPEG2 Copy/report comparison (2026-11-19).**
  Exact owned84394 real1080iMPEG2/AC3. Chromium/WebKit fallbackOff each explicit
  refusal/no replacement; On each exactly one libx264 replacement with actual
  decoded pictures. Four normal diagnostic downloads/ZIP hashes and bounds,
  defaults unchanged/cleanup0. Initial assertion correction is harness-only,
  not runtime change. Compact artifacts/results/WEB-103/RESULT.md. No phone,
  acoustic, server-write, publication or unrelated-matrix claim.

- [x] **WEB-102 - Isolated real disk-pressure/resource-stop gate** (WP16-006),
  2026-11-19. Actual production monitor/shared provider plus real FFmpeg in a
  private192MiB tmpfs passes22checks: free201297920→100634624bytes, explicit
  protective stop464ms;64MiB output budget stop484ms. Exact owner/threads retire,
  unrelated sentinel survives, new healthy producer completes. Networkless/
  read-only/cap-drop/512MiB/oneCPU sandbox reuses pinned DEV image, then retires.
  No server/host filesystem pressure, stock or playback settings changed.
  `artifacts/results/WEB-102/RESULT.md` retains exact scope; not physical-browser
  or production-server ENOSPC certification. Seven offline harness contracts
  pass, actual class compiles Java8. Remaining WP16 scope stays independent.

- [x] **WP05-006 — CEA regression and completeness audit** (P05; dependencies
  P03/P04). Actual unchanged broadcast prefix inventories168complete708service1
  packets; actual iPhone211522 PASS4 service1/absent2 clear/return/seek-newframes,
  exact profiles/Stop/observer restored.23generated608CC1-4/708standard+extended
  vectors,18authority/18loss and both-engine12DOM checks pass. Prior actual608/
  stock callback/Off evidence retained. Missing broadcast CC2/4 and partial708
  SWA/delay/style/charset behavior explicitly documented, not certified by labels.
  Compact `artifacts/results/WP05-006/RESULT.md` owns source/hash/build/limits.
  Property-present peer remains independently open in WP05-005.

- [x] **WEB-101 - Clear ordinary subtitles at confirmed presentation EOF
  (WP04-007),2026-11-19.** Phone201908 has480red pixels after real EOF; pure
  browser callback now retires broadcast/ordinary caption presentation once
  only with decoded/actual-ended/current-source/clean-completed/file-tail proof.
  No media Stop/restart/seek or Core/plugin API change. DVD/menu, user Pause,
  live/failed/truncated/unknown and stale replies are guarded. Fail-before/
  pass-after95player, both-engine DVB EOF7/ordinary7/DVD11, clean194input/
 13commands exact WAR15e888cd/packagef900c899 PASS. Normal manager202559 and
 15served/stock20/INI/engines verified. Actual phone203814 PASS8, including
 480red tail at1.377s -> real ended4.093s/0pixels, reconnect0stale/new English
 480pixels, exact profiles/observer/Stop restored. Ordinary20905 natural90.118s/
 2153nativeframes/ended/no Buffering PASS3 at204331, exact owned Stop accepted.
  One intervening1.870s native decoder stall remains unproven under broader
  WEB020/WP16; it had NO ended event and is not claimed fixed by this callback.

- [x] **WP04-007 — Lifetime and field validation (P04),2026-11-19.** Required
  visible Off/On/language/seek/PMT/EOS/reconnect acceptance now qualifies the
  available stock Linux/phone scope, not every broadcast/GPU/device. Original
  r6 UK-source absence is superseded by unchanged Breakfast/Taskmaster proof:
  WEB020 original155assertions/11runs, WP03-008 signed delay/fullscreen/natural
  clears, repeated Off stress, supported Copy/strict negatives/software/QSV
  and fallback. Current original phone201504 PASS5. Generated fixture84502 is
  separate: four valid-CRC PMTs/two distinct480pixel languages/no-service/
  restoration, actual decoder4phases. WEB100 fixes source-ahead early clear;
  WEB101 fixes real EOF stale image. Actual phone203814 PASS8: source-timed
  removals15.975s/32.195s, restored Spanish49.188s, new-generation seek, real
  EOF0pixels, idle reconnect0pixels/reopened English/newframes. Exact profiles,
  original STV CC state, observers and owned Stop restore; cleanup0. Bounded
  queues/late-generation guards retain vector/DOM proof. Old unclassified
  intermittent Off/native observations remain WEB020/WP16, not erased or
  attributed without evidence. Compact artifacts/results/WP04-007/TRANSITIONS.md;
  original scope docs/parity/p04/{REPORT,VALIDATION,FIELD_ACCEPTANCE}.md.

- [x] **WEB-100 - Source-timed DVB PMT retirement (WP04-007),2026-11-19.**
  Actual phone200125 lost English at11.517s for source16s removal. Source
  pump reads5s ahead; decoder clear used anchor0 and metadata had no time.
  A browser-only timeout cannot recover the missing source timestamp. Owning
  decoder now timestamps PMT removal/restoration and selectionChangedMs on
  source PTS; browser waits using its caption-offset clock. Explicit Off/user
  selection/old peers remain immediate; no Core/stream/transcoder change.
  Decoder/controller fail-before/pass-after,32DVB/PMT4/generated4/timed clear,
 18service-loss/TT5/DVB3 and both engines6bitmap+12captionDOM checks PASS.
  Clean194input/13command archive matches WAR7962d389,220Java8/72assets;
  normal manager200758 installs package464f2696,15served/stock20/INI/engines
  match. Phone201326 PASS4: English480white/Spanish480red, English held through
 15.563s/cleared15.956s, removal and restored Spanish49.187s. Original UK201504
  PASS5 Teletext/DVB/Off plus actual video, exact profiles/observer/Stop restored.
  Broader EOF/reconnect combinations remain WP04-007, not inferred complete.
  Compact artifacts/results/WP04-007/TRANSITIONS.md retains scopes/results.

- [x] **WEB-099 - Current physical iPhone DVD motion accepted.** Installed
 099.2/WARb07ddf via normal manager141111, protected stock20 unchanged. Proven
  QSV crash139 fixed with DVD-only async_depth1; frozen native first-picture
  path gains guarded same-producer MSE recovery and failed-producer reporting.
  First600s counter-only pass was NOT motion acceptance: retain unique142308
  half-rate HDMI as an unclassified intermittent observation. Fresh Native and
  production MSE180s controls, exact580s passage, then209s+600s MSE repeat with
  actual decoded-pixel windows and later-passage HDMI show~24distinct pictures/s.
  User explicitly confirms **Now smooth**. Explicit synthetic same-producer
  native-to-MSE transition150137 passes120s/2893frames/zero recoveries, actual
  new pictures, no encoder restart, exact profiles/observers/Stop restored.
  92playback/40command/11DVD DOM per engine/clean190input build pass; no full
  GPU D/F/E or universal DVD claim (software D/F +QSV encode). Earlier half-rate
  root cause is NOT proven; unique failure evidence remains for recurrence.
  Compact artifacts/results/WEB-099/RESULT.md records scope and comparisons.

- [x] **WEB-098 - Actual live-TV programme handoff.** Corrected the browser
  MiniClient bridge's discarded ended signal using existing stock four-byte
  Pull -1 EOS, only for the exact successfully completed HLS presentation.
  No Core patch, detailed-stats negotiation or forced Watch/channel tune.
  Before: actual ABC7.1 stopped at13:00Z/17,840frames; old native84259 retained
  >150s despite clean encoder exit0/ENDLIST. Unit reproduced the missing signal.
  Normal manager131032/WARfb0de3 installed, stock20 verified. After: real phone
 132126 WTTW11.1 Wild Kratts84274→Weather Hunters84275 at13:30Z automatically;
  new HLS/native clock0.817→10.958s and243newframes over10s, full QSV D/F/E,
  no second tune, exact phone Stop/profiles/schedule/zeroencoders restored.
  Recording-tail131900 PASS3 remains finite/no forced next channel. Focused
 33unit/socket,26seek,DVD wire,10ownership,87playback and7harness contracts
  pass. HDMI133013review confirms visible fullscreen output. Compact
  artifacts/results/WEB-098/RESULT.md retains scope; no audible-sync claim.

- [x] **WEB-080 - Owned future Record acceptance.** User explicitly authorized
  test reservation creation/removal. Actual stock232 production portrait Guide
  in WebKit114512Z and Chromium114551Z each passes3rows: one Record on previously
  unscheduled/media-free future airing32620, actual manual/scheduled confirmation,
  exact saved profiles and cancellation restoring the original empty schedule.
  No EPG fixture was injected: this is a newly test-owned reservation on a real
  guide programme, under that explicit authority, not an existing user reservation.
  Earlier114359 query/body oracle mismatch was corrected and its reservation
  safely cancelled. Physical finger acceptance remainsWEB023. Compact
  `artifacts/results/WEB-080/FUTURE_RECORD.md`; runtime096 unchanged.

- [x] **WP12-001 — Primary audio and source changes** (P12,2026-11-19).
  **Acceptance:** Leading NAR cannot override requested primary; missing language
  follows explicit policy. WEB089actual phone and6static host cases12assertions
  qualify selection/fallback. New canonical32s PMT0→1/mono→5.1/lateNAR fixture
  qualifies actual QSV/decoder audio identity across change: Chromium/WebKit
  primary5PASS each, WebKit explicitlateNAR4PASS; Chromium lateNAR4functional
  assertions PASS with overall FALSE cleanup-query timeout, then independent
  0UI/process/activity/stock20 verification. Preserve that timeout as unresolved
  WP16operational evidence, not a product fix or blanket field PASS. Source
  tail-probe late-PID discovery is not live UI refresh; growing/live WP11 and
  acoustic WP12-007 stay separate. **Status P12:** COMPLETE_LOCAL.
  **Evidence:** artifacts/results/WP12-001/AUDIO_TRANSITION.md,
  artifacts/results/WP12-001/AUDIO_FALLBACK.md, artifacts/results/WEB-089/RESULT.md.

- [x] **WEB-096 — Same-producer native-HLS first-picture fallback** (WP16-002
  child,2026-11-19). Native3/4beforefirstpicture + allowed fallback attaches
  SAME exact playlist through MSE once; no server retry/guessed clock/profile
  change. Strict/remote/DVD/stale/late/network/unsupported guards preserved.
  Fail-before/unit87/DOM23perengine/PWA8/clean189input/normal manager073911/
  package-live-source/stock20 PASS. Actual Chromium cold/hidden/warm3rows/
  sameproducer0recoveries, WebKitMSEfunctional rows, updated phone UK5/ordinary
   20s/PAL/nativeclock/Stop/profiles pass. WebKit hidden unobservable, original
  native strict unsupported and prior074835HTTPtimeout remain explicit, not
  claimed cured by a later PASS. Compact artifacts/results/WEB-096/RESULT.md.

- [x] **WEB-095 — Clear a removed broadcast subtitle service** (WP03-008/
  WP04-007 child,2026-11-19). Browser-only explicit numeric retirement clears
  owning text/bitmap/queue while legacy unknown/positive/new-generation state
  remains safe. Fail-before/16Node/4actual generated-PMT/affected DOM/stock
  original-source WebKit25/Chromium6/actual phone5+ordinary20s/clean187-input
  rebuild PASS on manager063133/WAR0ea88e,20stock hashes unchanged. Exact saved
  defaults/nativeOff restored, Stop/unload/observer cleanup pass. No claim
  this explains historical132824. Compact artifacts/results/WEB-095/RESULT.md.

- [x] **WP03-008 — Transport and field gate** (P03,2026-11-19).
  Original scope: original-source/video-copy/hardware/software fallback through
  MPEG-TS/HLS and available unchanged UK; acceptance requires real visible/timing
  evidence, not generated-only proof. Historical r5 unavailable-source status
  superseded by11actual runs155assertions, later strict/allowedCopy8, signed
  delay/fullscreen/natural clears, repeatedOff and current095host+phone checks.
  Supported paths pass; strict interlaced-H264 browserCopy remains explicitly
  unsupported, not fabricated playable output. WP04/WP16 lifetime/all-service
  and old132824unclassified failure remain open independently. Original refs
  docs/parity/p03/{REPORT,VALIDATION,FIELD_ACCEPTANCE}.md preserved as historical;
  current consolidated proof artifacts/results/WP03-008/RESULT.md.

- [x] **WP14-006 — Approved connection tests and spooling.** For an explicitly
  configured writable diagnostics/config destination, implement bounded
  write/read/hash/delete, atomic output, retry spool and cancellation; opt-in
  only. **Acceptance:** never write recordings/delete user files; retain a
  bounded recoverable export and redacted stage-specific errors on failure.
  **Status2026-11-19:** COMPLETE_LOCAL. Actual stock232 approved mounted local
  folder:19rows PASS including12 failed writes/newest10 retained/hash-exact
  retry/advancing playback/profile preservation. Exact original environment
  restored/default-off refusal/browser download/stock20 PASS. No SMB/NFS or
  physical phone export assertion. Existing cancellation unit/DOM proof retained.
  **Parent:** P14. **Evidence:** artifacts/results/WP14-006/RESULT.md;
  docs/parity/p14/{REPORT,VALIDATION,FIELD_ACCEPTANCE}.md;
  tests/P14DiagnosticSupportSmoke.java.

- [x] Field-run D/E on Chrome and iPhone Safari and save result JSON.
  **Parent:** Outstanding v3.2.23 field acceptance. Actual2026-11-19 iPhone
  native HLS and Chromium153 comparisons complete: D MPEG2copy720p59.94 is
  unsupported/no decoded picture; E H264transcode720p59.94 advances. A/B/C
  controls agree. Profiles unchanged, temporary phone frame removed. Capability
  comparison PASS is not MPEG2 support or acoustic/finger acceptance.
  **Evidence:** artifacts/results/WEB-023/CODEC_FIELD.md and listed machine JSON.

- [x] **WEB-037 - Remaining cellular/VPN menu-rendering acceptance.** Home-Wi-Fi
  SageMC redraw follow-up is user-confirmed in the ledger2026-11-16; do not
  repeat that implementation/matrix without a regression. The original WAN
  behavior still needs a separate physical test. Measure native
  graphics/menu delivery versus browser decoding/drawing/layout before fixing.
  Preserve sharper high-DPI graphics, phone controls, protocol ordering and
  playback. Add bounded timing diagnostics/regression coverage for any proven
  browser bottleneck; run affected renderer/orientation/input gates and stock232
  installation/actual iPhone check. Do not lower resolution as an implicit fix.
  **User clarification:** specifically STV menus over cellular/VPN, not local
  overlay/settings. Native commands and GFX require network round trips; video
  bitrate does not control STV graphics. Real phone/WAN latency is unmeasured.
  **Investigation:** paired Wi-Fi discovery unavailable23:24/23:35Z (no expression
  executed). Real stock232 LAN Chromium DPR3 profile: four Down focus moves,
  next observed flip31.2..34.5ms (not causal input-to-photon), HTTP8.1..10.6ms,
  zero server GFX
  backlog/errors,22,490 packets/3.4MB during sampled startup/navigation. This is
  host-browser evidence, not an iPhone or WAN pass. Both browser fixtures process24
  black-matte frames with zero stage layout reads: repeated full-screen mask
  layout is NOT reproduced as the cause. No speculative runtime fix deployed.
  Initial investigation had one recording/phone live TV; no interruption/restart.
  **Implementation/tested:** count-only scheduler cap
  128→1024 while retaining8ms budget and complete ordered GFX. Controlled3072
  simple-command burst uses4 timer yields versus25 observed before; pixels,
  compressed-image dependencies and immediate media Stop pass in both engines.
  Add bounded input send-queue/HTTP/failure, frame-queue/decode/scheduling
  diagnostic counters.2 orientation,4 high-DPI,8 geometry,26 recovery,11 P14,
  15 graphics smoke rows and package69 assets/190 Java8 classes pass. WebKit
  host baseline had1987ms decode/276ms draw outliers, not physical iPhone proof.
  **Installed after user approval:** stock232 manager3.3.0.20261113.012040;
  independent preflight0 recordings/UI/connected clients, eight served assets/
  20 protected hashes pass; no restart. Actual phone inspection unavailable,
  so refresh/reopen and physical WAN retest remain pending. Real host WebKit
  loads037/diagnostics but still has3024ms decode/10592ms frame-queue outliers:
  installation is NOT a sluggishness-fix certification. Preserve open JSON
  evidence; investigate browser backlog with actual phone measurements next.
  Compact artifacts/results/WEB-037/PROGRESS.md retains hashes and boundaries.
  **2026-11-15 home-Wi-Fi follow-up:** actual852x393/DPR3 phone,1704x786
  native canvas; idle decode/queue is fast, but bounded focus tracing catches
  1500ms gaps and late rejected frame ACKs (100 timeouts/1630 waits at baseline).
  Command HTTP acknowledgements remain roughly10ms. Touch-arrow fixture sends
  exactly one command per tap in Chrome/WebKit; no key mapping change justified.
  Candidateweb037.2 arms exactly one pending Fetch read before current-chunk
  parsing, addressing the modeled WebKit322545 withheld-final-chunk mechanism.
  Modeled before/after, frame pacing, rendering/order/Stop, recovery and PWA
  gates pass. Build/package pass; normal-manager installation and actual phone
  redraw acceptance continue. Do not claim a physical fix from the model alone.
  **Physical correction:** user reload confirms037.2 still sluggish; exact phone
  verified037.2 loaded. Temporary existing-long-poll trial gives Down first
  highlight67ms/settled290ms and Up48ms/settled282ms, all26 frame ACKs accepted,
  original highlight restored. Trial globals automatically restored; no settings
  persisted. Candidate037.3 now selects finite polling for iPhone/iPad, aborts
  retired polls and preserves immediate media control across image decode.
  Ten policy/six browser poll/reconnect/Stop checks pass. Manager055735 is
  installed;71assets/207Java8 package,13served assets and20stock files verify.
  Host WebKit emulated-iOS real touch arrows:41waits/0timeouts/queue0/no errors.
  Final actual phone reload unavailable060026/060138UTC (no inspectable page,
  failed before expression); final037.3 physical touch acceptance remains open.
  Compact IPHONE_REDRAW.md retains the full distinction and build hashes.
  **User confirmation2026-11-16:** "That looks fixes" after the second-update
  discussion. Record as reported physical home-Wi-Fi symptom acceptance, not
  a new independent inspection of loaded assets, long-run/WAN or all-iPhone pass.
  **Closed scoped2026-11-19:** current manager040356/main092.1, actual user's
  cellular/VPN route/HDMI/real BLE six-key sequence0→1→2→3→2→1→0 all visible,
  no late selection queue. Physical preview/fullscreen/30s+60sseek/rolling CEA/
  stable Pause/resume/natural Stopped and final explicit unload pass. No new
  runtime change, calibrated WAN latency, finger/long-press-icon or universal
  route claim. Original investigation above is historical, not a current open
  installation request. **Final evidence:** artifacts/results/WEB-037/
  CELLULAR_VPN_20261119.md and dated2026-11-19 acceptance.


- [x] **WEB-094 — Clear prior CEA service on empty-service switch** (WP05-006
  dependency,closed2026-11-19UTC). Failing-before decoder regression,23service
  vectors and Chrome8/WebKit8 production controller/DOM checks PASS. Explicit
  same-service no flicker/paused clock/disabled/seek/future/memory preserved.
  Manager040356/decoder-SW094.1, actual stock Chromium040837/WebKit041108 each
  seven CEA startup/seek/CC2empty→CC1→Off/same A/V/fullQSV/Pause rows PASS.
  Actual phone041528loads094.1;041703ordinary46→527frames/0.99877x/native+8.46ms/
  Pause/Stop/profiles PASS. Clean build188/currentWARa9de87 matches package/live.
  Full physical608/708 service discovery is NOT inferred. **Evidence:**
  artifacts/results/WEB-094/RESULT.md; regression/controller/field source tests.

- [x] **WP16-001 — Unit, malformed and isolation gates** (P16,current affected
  module qualification closed2026-11-19UTC). **Acceptance:** changed modules
  have positive, negative, cancellation/wrong-session evidence; parser/protocol/
  timing/resource/isolation gates. P02/TT/DVB34/28/32, native/DVD wire, caption
  vectors/controller, new actual2threads×100decoder epochs PASS. Disc8/cache10/
  lease10/playback82/current service23, mirrors13/metadata3 PASS. No physical
  field or multi-client field claim from generated concurrency. **Evidence:**
  artifacts/results/WP16-001/RESULT.md and selected-unit.log; ConcurrentSubtitleSmoke.

- [x] **WP16-005 — Hardware and fallback matrix** (P16,available Linux scope
  qualified2026-11-19UTC). **Acceptance:** requested/effective codec/decode/filter
  evidence, strict/allowed fallback, every untested vendor/OS explicit. Original
  UK real vendor matrix155rows and later Copy/strict/current094actualQSV prove
  stated encode/decode/filter/software/fallback scopes. QSV observed; software
  libx264 observed; unavailable-NVENC permitted fallback is NOT NVENC hardware
  success. NVENC/AMF/other GPU hardware and Windows remain UNTESTED; browser
  hardware decoder selection is opaque, never inferred from server QSV.
  **Evidence:** docs/parity/2026-11-17-ACCEPTANCE.md; WEB020UK_BROADCAST_MATRIX;
  WEB069/WEB094RESULT and WP12-004 ledger. No broad matrix replay.

- [x] **WP17-002 — Versioned release metadata** (P17,current unpublished
  candidate metadata qualified2026-11-19UTC). **Acceptance:** implemented/
  verified support only, stock/optional and remaining boundaries explicit.
  VERSION/release/UI/health/package3.3.0, manager040356/epoch1795061100;
  BUILD_INFO current WAR/ZIP/MD5/Linux+WindowsXML hashes match. Old3.2.30
  validation counts are explicitly historical, not current physical proof.
  New metadata3guards PASS and wired into validation. No new runtime version
  or public release implied; final publication still requires approval.
  **Evidence:** BUILD_INFO.json; tests/test-build-info.py; WP17-003RESULT.

- [x] **WP17-001 — Close the fix ledger** (P17,reconciliation scope closed
  2026-11-19UTC). **Acceptance:** every pinned relevant entry has an explicit
  current implementation/task resolution; preserve reasons and unresolved
  scope.248entries mapped to canonical IDs, no omissions/duplicates. New
  reconcile-fix-ledger.py preserves pinned historical status/reason/evidence
  and adds scoped complete/open/optional/superseded/platform dispositions;
  six guard tests PASS. Remaining target tasks stay open, not universal PASS.
  **Evidence:** docs/parity/UPSTREAM_FIX_LEDGER.json; owning task dated proof;
  tests/parity/test_fix_ledger_sync.py. No new upstream pin or remote lookup.

- [x] **WP17-003 — Independent build and archive check** (P17,affected current
  candidate scope closed2026-11-19UTC). **Acceptance:** clean Git-less build,
  exact runtime/embedded-WAR verification and retained unedited test transcript.
  188runtime/test inputs, final archivefb194c5af082; cleanWARa9de87 equals
  installed and installer WAR;216Java8/72assets/stock20 pass. Disc8/cache10/
  lease10/playback82/profile9/service23/DOM8each/Chrome23/WebKit23/PWA8 PASS. Minimal build inputs
  are not a full published source handoff. Earlier ec6e snapshot superseded
  after093/094 changes. **Evidence:** artifacts/results/WP17-003/RESULT.md and
  clean-build-web094.log. Java11's independently compiled package passes its
  own identity checks; no cross-compiler byte equality claim. No private config/
  media, publication or broad matrix replay.

- [x] **WP17-005 — Keep task history durable** (P17,workflow qualified
  2026-11-19UTC). **Acceptance:** stable IDs, dated scope/evidence and canonical
  mirror maintained together; no erased completion history. Canonical task
  reconciler7guards and new upstream-resolution6guards enforce checked scope,
  missing/duplicate refusal and optional approval boundaries. WORKFLOW records
  pre-commit ledger/order/manifest steps. This process closure is not closure
  of unrelated remaining feature tasks. **Evidence:** scripts/reconcile-task-index.py,
  scripts/reconcile-fix-ledger.py and tests/parity/test_*_sync.py.

- [x] **WEB-093 — Native Safari short-feature stall after one-picture menu**
  (closed observed compatibility-recovery scope2026-11-19UTC). Two physical
  failures show partial native1.36/1.87s, emptybuffer/noerror versus clean
  server4.963s/ten segments/ENDLIST/exit0. Client-only guarded12s one-shot SAME
  producer MSE handoff at last actual time, no server seek/reencode/EOS fake;
  pause/strict/source/menu/remote-route guards. Manager033113/playback-SW093.1,
  playback82/Chrome23/WebKit23/PWA8/package/live/stock20 pass. Actual phone
  033423 four rows: real BLESelect/native stall→sameproducerMSE/new57+frames/
  zero producer recoveries/newroot/Stop/profiles/remote restoration. Ordinary
  033747 Watch/seek/20s47→526frames,0.9986x/nativeclock-59.6ms/Pause/Stop pass.
  Safari-internal cause remains unproven; no universal DVD/cast/WAN claim.
  **Evidence:** WEB093RESULT. No publication/stock Core change.

- [x] **WEB-091 — Installed-plugin ffprobe for DVD inspection** (WP10-004
  dependency,closed2026-11-19UTC). Failing original actual API and resolver
  unit prove wrong PATH-only lookup; reuse existing MediaProbe resolver and
  override, no binary/PATH/Core change. Manager025903/ec6e,Disc8/cache10 and
  actual stockWebKit030512/Chromium031017 nonfirst83871 five rows each pass
  explicit title2 duration/three chapters/native playback/root/teardown.
  **Evidence:** WP10-004RESULT; unrelated initial URLError remains unproven.

- [x] **WP10-004 — Title and chapter metadata** (P10,closed available stock
  Linux browser scope2026-11-19UTC). **Acceptance:** multi-title extra-first
  disc selects/reports intended title/chapter, title/library clocks distinct.
  Authored Main→title2, native11978ms/chapter1 versus library1ms; explicit
  title probe11.995s/three title-relative intervals. Both real host engines
  five rows and normal manager/stock proof pass; no title1/largestVOB guess,
  metadata rewrite or exact-frame/all-disc/physical-iPhone claim.
  **Status P10:** COMPLETE_LOCAL. **Evidence:** WP10-004RESULT,p10FIELD.

- [x] **WEB-092 — Keep an actively consuming idle event stream alive** (closed
  2026-11-19UTC). Original90s desktop menu expiry reproduced three times;
  client-only bounded actual-byte/nonmatching-producer receipt, no timer or
  diagnostic heartbeat/clock/event drain/Core change. Manager025903/092.1,
  bothDOM23/Java lease10/lifetime4/PWA8/package/stock20 pass. Installed actual
  Chromium030153 survives105.39s idle/21samples/fivereceipts/preferences,
  then real page close with lost exact Stop beacon auto-retires native/UI in
  70.19s, no Stop/replacement to manufacture success. Earlier source105s pass
  had premature close TEST oracle, separately corrected; not expiry proof.
  **Evidence:** WEB092RESULT,stock-idle-browser.py; no publication.

- [x] **WP12-005 — Remaining quality controls** (P12,closed supported controls
  scope2026-11-19UTC). **Acceptance:** enabled knobs reach verified commands/
  runtime; Copy ignores encoding bitrate/GOP/B settings, valid bounds/migration.
  Java8policy8/quality10/profile9 and generated real production3plan test pass:
  800/YADIF/480/29.97/GOP1/B0 and1600/BWDIF/720/23.976/GOP3/B2 output correct
  progressive height/FPS/keyframes/B0vs114/payload819900vs1637376bytes; Copy
  payload/hash identical to high despite12345/GOP7/B3. Actual phone700/1000
  fullQSV/Pause/exact profile restoration is separate WP12-003 evidence.
  No every-GPU or receiver claim. **Status P12:** COMPLETE_LOCAL.
  **Evidence:** WP12-005RESULT,P12QualityRuntimeSmoke,p12VALIDATION.

- [x] **WEB-090 — Stock-compatible browser-local forward speed** (WP12-006
  child,closed2026-11-19UTC). Explicit per-recording0.5/1/1.5/2x, actual status,
  unchanged STV controls/Pause/profiles, same-source seek retention and Stop/
  new-source/DVD reset. Native stock Pull rate boundary remains unavailable;
  no Core/reverse/frame-step claim. Manager022105/090.1, Chrome22/WebKit22DOM,
  playback77/profile9/policy8/quality10/settings4/mobile56/PWA8 pass. Actual
  iPhone022446/022558 five rows each, newframes/sameHLS/native clock errors
  -49.5/-172.7/-99.3/-25.6ms, Pause/reset/teardown; affected actual stockWebKit
  DVD023144 four rows pass. **Evidence:** WEB090RESULT; no publication.

- [x] **WP12-006 — Rate, frame-step and transport controls** (P12,closed
  supported browser scope2026-11-19UTC). **Acceptance:** effective action is
  truthful, local/native controls do not fight, DVD mapping unchanged. Old
  nominal0.25..4 is reconciled to qualified local0.5/1/1.5/2; other rates/
  reverse/frame-step stay unsupported/unadvertised. WEB090 implementation,
  actual phone rate/clock/Pause and actual affected DVD pass as above.
  **Status P12:** COMPLETE_LOCAL. **Evidence:** WEB090RESULT,p12REPORT.

- [x] **WP13-003 — Opt-in unified graphics** (P13,closed available stock-Linux
  scope2026-11-19UTC). **Acceptance:** repeated format256Y/UV updates/cache/
  unsupported-video-handle fallback plus actual stockDVB/Push OFF/ON A/B,
  not capability text alone. **Status P13:** COMPLETE_LOCAL.
  Java10 and production DOM Chrome12/WebKit12 PASS (same handle red/blue/
  green,unload,mode11handle fallback,OFFreconnect/lifecycle). Actual stock232
  hostWebKit original TT/DVB OFF/ON7rows each and native DVDPush OFF/ON5rows
  each PASS;4,022,272pushedbytes/127media pushes, new pictures/highlights,
  exact teardown. Actual diagnostic OFF/ON/OFF3rows:10opcode families,
  unknown0,frame timeouts0,queue0. Generated handles are labeled separately
  from actual stock compatibility; physical iPhone/vendor video texture/
  acoustic/WAN certification not inferred. Optional default remainsOFF,
  no runtime/Core change. Evidence:p13FIELD/VALIDATION,WP13-003RESULT.

- [x] **WP12-002 — Output and delay scope** (P12,closed2026-11-19UTC).
  **Acceptance:** supported session/default scope, signed delay/effective
  output, -4000..+4000ms/25ms controls and restart/re-anchor explanation, no
  AndroidAudioTrack/HDMI claim. **Status P12:** COMPLETE_LOCAL.
  Java/profile bounds and generated MPEG2/AC3→H264/AAC filter path prove
  sign/reset: -500/0/+500 onsets0.527/1.027/1.527 and AvSyncManager
  1.026687/1.526687/2.026687s. Chrome/WebKit16DOM rows verify current-position/
  pause/owner wiring; actual phone +250/0 consumer change preserves settings.
  UI explains re-encode/Copy/re-anchor. Evidence:p12VALIDATION/REPORT/
  FIELD_ACCEPTANCE,WP12-002RESULT,WEB089RESULT. Receiver/ARC acoustics remain
  separately openWP12-007,not a closure claim.

- [x] **WP12-003 — Debounced live changes** (P12,closed2026-11-19UTC).
  **Acceptance:** cancelable/same-position latest settled quality/delay/track
  change preserves Pause/captions/native GFX; no unbounded replacements or
  obsolete winner. **Status P12:** COMPLETE_LOCAL.
  Production DOM Chrome16/WebKit16 include sixinputs→oneApply, delayed first
  request→one latest successor/no superseded persistence, source-change→no
  stale profile/replay. Corrected test uses actual media/pause event, not
  ignored videoPause. Actual phone012423 one700/+250→one1000/0 restoration,
  ready4/Pause/exact preferences/native defaults;014106 original Auto/NAR/
  Auto adds track path. Earlier physical~74s/Pause quality restoration then
  41caption samples/new235frames verifies warm captions. CompactWP12-003
  PROGRESS and WEB023/ESP32_PHYSICAL_CONTINUATION preserve scope. Not real
  finger-slider, PMT transition,receiver or WAN certification.

- [x] **WEB-089 — Recognize original-broadcast NAR audio tags** (WP12-001 child,
  closed2026-11-19UTC). Original Breakfast Auto incorrectly selects NAR1
  instead of eng4 with no title/disposition hints. Exact-tag owning-policy
  correction preserves explicit track/language and unrelated titles. Failing-
  before assertion,7policy/10probe-cache/9profile/13ChromiumDOM cases PASS.
  Manager013709/WAR3b6f3fe7dc6a,72assets/216Java8classes/package/liveWAR/
  14served/20stock checks PASS. Actual iPhone014106 four rows: real activation,
  Autoeng4→manualNAR1→Autoeng4, paused new consumers, unchanged saved/native
  profiles and fullQSV. Explicit test Stop after prior assertion can explain a
  stopped preview, not proof of a spontaneous decoder failure; separate80s
  and post-update125s no-Stop observations have advancing frames/HDMI pictures,
  including fullscreen. User confirms playback works. Compact WEB089RESULT.
  Broader WP12 PMT/layout/receiver/WAN scope remains separate, no Core/release.

- [x] **WEB-088 — Retire abandoned browser/native sessions** (WP08-008 child,
  closed2026-11-19UTC/Nov18Chicago). Browser beacon alone cannot guarantee
  cleanup after page loss; plugin-owned30s detached/90s half-open transport
  lease uses real state/media activity, generation-safe replacement and no
  diagnostic-status renewal. Normal manager153734/WAR395035c985a9;
  9policy/19servlet/4contracts/wire, both mock4viewport runs and actual host
  WebKit3+Chrome2 normal cleanup cycles plus1lost-beacon each PASS. Expiry
  37.010/35.868s retires UI/encoder/exact2spools. Actual iPhone010723Z four
  rows PASS: genuine one-picture/no-audio menu105s, one real BLEEnter/new
  feature18frames, natural new root, Stop decoderready0/no src/remote-playback
  false and unchanged profiles. Independent stock20/noencoders/0recordings
  verify. Prior stale-owner and missing-HID attempts are not rewritten PASS;
  cause of old input absence remains unproven. Compact088RESULT/PROGRESS.

- [x] **WP08-008 — Seek/reload/teardown** (P08, closed available Linux scope
  2026-11-19UTC). **Acceptance:** server-owned title seeks/chapter changes,
  Stop/replay and repeated disconnects preserve proper audio/menu/pause/clock
  ownership and retire producers/spools. **Status:** COMPLETE_LOCAL.
  Existing physical clock23observations, audio/title/SPU9rows and EOF/new-root
  evidence plus WEB088 normal/fault cleanup and physical105s four-row pass
  satisfy this scope. Evidence: p08FIELD_ACCEPTANCE, dated2026-11-17-ACCEPTANCE,
  WEB014/063/064/085/088 compact results. Windows, all-format certification,
  acoustic, gamepad and WAN remain separate; no Core changes/MCP dependency.

- [x] **WEB-085 — Presented DVD clock and bounded read-ahead** (WP08-004/007/
  008; WEB014/023 parent context, reconciled2026-11-19UTC). Reproduced missing
  fresh-STC anchor: old20s seek differs-18831ms; new actual host23samples each
  end160/192ms, phone120832Z23observations/11stable/new20s-origin pictures.
  VM reader chapter remains diagnostic, not presented identity. Browser12s/
  produced14s/input256KiB bounds pass actual35s FFmpeg hold14.52s/refill/FLUSH,
  wire/SPU6/realFFmpeg6/both DVD-DOM11+SPU3. Corrected oracle retains explicit
  custom4MiB only for oversized no-FLUSH stress. Actual PAL/sparse/ALADDIN
  cadence, audio/SPU9rows and new088 lifetime complete the affected scope;
  no all-disc/telecine/Windows claim. Compact085PROGRESS and088RESULT retain
  failed-before evidence, original menu-runner race and exact boundaries.

- [x] **WEB-087 — Native Safari one-picture DVD decoder compatibility**
  (WP08-006/WEB085, closed2026-11-18). Normal-manager145838/web087.1;
  76playback/6fixture guards, both production-DOM11rows each, actual phone
  151146/151514 four rows each and actual WebKit151750/Chrome152044 four rows
  each PASS. Same-producer bounded MSE handoff corrects native1us/no-picture
  menu; feature returns Native HLS. Stop restores remote-playback attribute,
  profiles unchanged, no server seek/recover/Core/encoder change. Compact
  `artifacts/results/WEB-087/RESULT.md` owns exact scope and prior unknowns.

- [x] **WP08-006 — Still-frame menus** (P08, closed2026-11-18).
  **Acceptance:** Authored background, audio and button/subpicture updates
  remain visible/interactive with or without ongoing audio; short cells can
  start/drain without waiting for a long reserve. Real MPEG-PS/FFmpeg and
  browser cases cover short audio/video-first cells; actual authored audio/
  SPU/menu gates plus true one-picture/no-audio phone and both host renderers
  qualify stated field scope. Explicit retained-picture state survives queue
  end; real Select starts new feature and natural root decodes a NEW picture.
  **Status:** COMPLETE_LOCAL. No all-format/Windows/acoustic claim.
  **Evidence:** p08 REPORT/VALIDATION/FIELD_ACCEPTANCE; compact WEB087RESULT
  and WP08-006PROGRESS; prior physical WEB014 audio/title/menu results.

- [x] **WP08-004 — DVD presentation clock** (P08/WEB085, closed2026-11-18).
  Actual stock WebKit/Chromium settled20s seek23samples each fixes old-18831ms
  anchor; final160/192ms. Actual iPhone120832Z23observations/11stable samples
  after one BLESelect/publicNext aligns authored20s origin plus five seconds
  of new pictures. Actual PAL/NTSC/sparse/native audio/SPU/chapter/title rows
  and deterministic wrap/explicitSTC/SPU/no-STC/future-cell guards pass.
  Reader VM chapter is diagnostic, not presented identity. No all-disc drift,
  acoustic or Windows claim. Evidence: p08/FIELD_ACCEPTANCE.md, dated parity
  acceptance, compact WEB085/PROGRESS and WEB014/REAL_DISC_ACCEPTANCE.

- [x] **WP08-005 — Sparse timestamps and cadence** (P08, closed2026-11-18).
  Real generated FFmpeg PAL25fps/one-input-frame cadence gates and actual
  iPhone PAL/sparse/ALADDIN new frames show measured normal speed over each
  settled6s window:1.0051/1.0034/1.00689x vs monotonic wall time. Sparse physical
  Spanish postseek/Pause20s/resume/Off and Stop pass. No forced frame-rate or
  Android Media3 timestamp patch, no all-telecine/subjective-motion claim.
  Evidence: dated p08 acceptance and compact WEB014 real-disc report.

- [x] **WP08-007 — Interactive buffering profile** (P08/WEB085,
  closed2026-11-18). Browser12s reserve stays separate; producer14s lead and
  native256KiB capacity cancel on FLUSH/Stop without held locks. Real35s source
  holds14.52s/refills; short still/audio-only realFFmpeg and70playback gates
  pass. Actual nine-row menu/audio/title/Stop/replay and sparse20sPause pass;
 122227Z phone naturalEOF/new decoded root passes73observations, no blind
  restart or fake clock/end. This is available buffering scope, not every
  startup latency/source/vendor. Evidence: dated p08 acceptance/WEB085 progress.

- [x] **WP09-007 — Authored and real-disc acceptance** (P09/WEB014,
  closed2026-11-18). Actual iPhone root/languages/audio/special submenus,
  equal-size replacement pictures/highlights, real BLESelect/chapter, title
  SPU/Off independent of menu highlights, English/Spanish HDMI tone identity,
  title2 and Stop/replay pass. PAL576/sparse480 root4716pixels and command-only
  menu-less ALADDIN moving/root/Stop pass; naturalEOF creates a new decoded
  root. Retain older scoped pointer/BLE evidence, no all-disc/angle/long-run
  acoustic certification. Corrected runner waits actual replacement, not old
  pixels/queued receipts/fixed2s. Evidence: p09/FIELD_ACCEPTANCE.md, dated parity
  acceptance and compact WEB014/WEB085 reports. Broader WEB014 remains open.

- [x] **WP06-004 — VobSub palette context and field acceptance** (P06 parent,
  2026-11-18). Acceptance: verified palette-present/missing/forced-only behavior,
  never infer palette from VOB alone. Normal-manager113129/stock232 and genuine
  external IDX/SUB/IFO over owned generated A/V fixture78951 pass22actual
  WebKit/Chromium rows: fullscreen/new-seek pictures/visible authored bitmap/
  clear, true forced-only exclusion, explicit missing context with A/V intact
  and hash-verified IFO restore, profiles/retirement/no JS errors. Local24/
  ordinary lifecycle/32DVB/34architecture and both renderers9each pass.
  Fixes palette validation, physical-ID mapping, per-packet forced filtering,
  original file PTS/offset and old-worker clearing replacement queue. Positive
  forced entries unavailable; do not claim that, physical iPhone, all sources/
  OS or acoustic scope. Source-owned helpers/requirements retain reproducible
  setup; historical r8 unavailable-sample notes superseded, not rewritten.
  Evidence: compact WP06-004/RESULT.md and dated p06/FIELD_ACCEPTANCE.md.

- [x] **WEB-086 — Guide timeout investigation classified NOT REPRODUCED**
  (parent WEB-020/023,2026-11-18). Initial093854Z exact failing phase is unknown;
  no runtime cause/fix claimed. Unchanged12-row WebKit/SageMC and Chromium/
  stock batches pass; scoped105239Z real WebKit Guide4rows/735programmes/
  107logos/selected native Info/no playback/no errors/exact retirement pass.
  Driver now retains phase/selection/detail/button geometry and failure image.
  Reopen stable ID with a new reproducible failure, not a fabricated PASS.
  Compact `artifacts/results/WEB-086/RESULT.md`.

- [x] **WP12-004 — Encoder/decode truth.** P12, closed2026-11-18 to the
  stated reporting/strict-policy scope, not every vendor/OS certification.
  P12AudioPolicySmoke6 and streaming-profile9 pass; generated truth vectors
  prove CPU decode/filter+GPU encode is not reported end-to-end hardware.
  Original-source stock232 mixed delivery matrix records actual QSV, libx264
  and unavailable-NVENC allowed fallback with truthful reason. Current094407Z
  QSV HLS run verifies effective h264_qsv/QSV decode/GPU filters/encode true;
  094724Z software MPEG-TS explicitly verifies software rather than codec-name
  or CPU-usage inference. WEB069 actual8strict/allowed Copy rows prove one
  active-only replacement or explicit refusal, not hidden transcoding. Native
  configured/browser saved profiles stay intact in final focused rows.
  Browser MediaCodec/HDMI authority and untested vendor hardware are not
  fabricated. Compact WP12-004/RESULT and dated acceptance preserve scope;
  no runtime change or repeat of unrelated completed matrices required.

- [x] **WEB-082 - Qualify native DVD library Play/fullscreen state.** Parent
  WEB-023, closed2026-11-18.083200Z normal Watch20819 stays behind SageMC Main;
  one ordinary TV shows fullscreen but native layout remains unknown. No GFX130
  or media rectangle emitted; not a proven offset/parser error. Exact public
  stock/SageMC widget identity now supplies optional preview/fullscreen evidence,
  including actual dynamic Main PRQST-1212481. Browser Play completion sends
  one TV only from fresh exact-source/no-modal proven preview. Unknown/custom/
  remote/unloaded preserve old path; no Watch replay/Core/MCP dependency.
  13public-layout/9fullscreen-intent groups and normal-manager092411 package/
  stock20/served14 PASS. Actual093252Z Play unknown→preview→fullscreen/one TV;
 093406Z real BLE autoplay and084moving feature/return/Select qualify input.
  Final WebKit/SageMC and Chromium/SageTV7 each12affected field rows pass:
  three Info types without playback,107logos, exact canonical fullscreen Play,
  new presented video, active rotations/profiles/independent retirement.
  First WebKit guide-response Timeout remains separate unproven evidence,
  not silently labeled fixed; final gates have zero JS/cleanup errors. No
  household settings/Core/175/185writes/publication. Compact082RESULT.

- [x] **WEB-084 - Native DVD return-menu Select routing.** Parent WEB-014/023,
  closed2026-11-18 to its input scope. Before091527Z trusted BLE Enter/native20
  remains on returned root; exact same disc/UI public208 works. Stock generic
  Select/STV routing lacks explicit DVD-target intent. Owning Web bridge uses
  supported DirectPlaybackControl208 only for exact local active native DVD,
  loaded/public menu/no-modal/qualified stock or SageMC OSD. No Core changes,
  MCP production dependency, other-key remap or retry after unknown dispatch.
  13layout/9fullscreen-intent/9DVD-Select guard groups, normal-manager092411,
  214Java8/72assets/packaged WAR/14served/stock20 PASS. Actual093354Z BLE gate:
  moving feature→new decoded authored root,69samples;093548Z one real BLE
  Enter20→moving feature/native not-menu, two bounded public-route traces.
  093633Z3544frames/time35.936s/noerror/noBuffering/profiles preserved; native
  raw39.472s independently confirmed. Chapter command later refused by its
  early-feature guard before dispatch; that is not chapter-clock certification.
  093747Z exact Exit/sourceclear/settings and independent idle verified.
  Compact084RESULT retains full boundary; broader DVD clock/cadence stays open.

- [x] **WEB-081 - Recording tail and native-HLS buffer ownership.** Normal
  manager042325/playback-SW081.2, main080.1/mobile079.3 unchanged. Two failing-
  before regressions prove finite ordinary tail and native reserve pauses.
  Known-completed source tail<=250ms/end agreement<=1s; native Safari owns
  decoded range transitions, no time/ended edits, user Pause/autoplay override
  or producer restart.70playback/8PWA/11DVD-DOM each host engine/72assets/
  213Java8/14served/20stock gates pass. Actual phone042911Z observes827frames,
  native ended at90.1055s, no Buffering/profiles unchanged; real BLE activation
  042809Z preserved Safari policy. Actual044152Z DVD direct public Select:
  moving feature→new decoded menu, generations4→5,2150presented/4716SPUpixels,
  no message; decoder proof, not SageMC preview/finger navigation. WebKit
  strict Copy044504Z16rows/no errors/cleanup[] also passes. Final0activity/
  encoders before approved idle phone reopen. Compact081RESULT; raw retired
  recoverably except minimum broader023preview/bridge failure evidence.

- [x] **WEB-073 - Identified Copy initial-reserve deadlock.** Original
  230042Z pauses0.256880724 before actual buffer0.746333..183.125333, blocking
  hls.js repair and provoking replacement60.257s. Failing-before regression;
 073.1 once-only real initial sample<=1s, Copy+HLS/MSE, unchanged anchor/no
  re-encode/request/frame invention.14negative profiles/setter no-replay and
  current70playback cases pass. Final installed081.2 WebKit strict original
  Breakfast Copy/HLS044504Z16rows PASS actually exercises alignment at source
 45s/sample0.626333; advancing post-seek video, exact new producer/source
  clocks, Teletext/DVB/Off, profiles and cleanup[] pass. This closes identified
  reserve mechanism, not all intermittent freezes or Chromium interlaced Copy
  support. Unclassified162407/220422/224028 traces stay preserved under020.
  Compact073RESULT retains chronology and evidence disposition.

- [x] **WEB-078 - Explicit Reload webpage action.** Same-URL App action,
  separate from Reconnect/list Refresh, loaded-source confirmation and saved
  preference preservation. Existing two actual host Chrome/WebKit cases,
  8PWA/4spacing/package/served/stock gates pass. Physical phone040758Z App
  setting prepared visibly/focused with source=false; one ESP32 BLE Enter
  then independent040854Z read proves changed page origin, same client/
  stream/portrait preferences, source=false and app078.2. No forced autoplay,
  blind navigation replay or physical-finger claim. Compact078RESULT records
  prior intentional-disconnect gap and this completed scoped acceptance.

- [x] **WEB-079 - Portrait grouped library/folders and two-axis Guide.**
  Normal manager3.3.0.20261118.002951, main080.1/mobile079.3/CSS079.2/SW080.2.
  Series/import-relative folders/category/all/breadcrumbs and searchable500
  library bound; public relative-path metadata only. Guide four-hour/two-axis
  duration grid, sticky headers,107real station logos, bounded selected-details
  card,6000airing cap. No Core, filesystem browsing, settings mutation or
  duplicate player. Model/Java,6new-library+6deck Chrome/WebKit320/393/768,
  8PWA/4spacing/2reload,72assets/213Java8/14served/20stock gates pass. Actual
  WebKit003241Z/SageMC and Chromium003347Z/stockSageTV7 each12PASS, errors[]/
  cleanup[],637airings/107decoded logos, correct Info/native fullscreen exact
  Play/new frames/active rotation and preserved profiles. Original STV restored,
  independent0activity. Physical phone remains023; actual future Record080 is
  separate. Raw completed evidence retired recoverably; compact079RESULT.

- [x] **WEB-080A - Portrait explicit actions and qualified native Info.**
  Parent080, implementation/available-host scope. Portrait defaults Recordings,
  optional Controls; landscape native STV unchanged. Guide live/recorded Play,
  explicit future Record/status and Info, plus media Info. Exact public scoped
  known-menu context, no Watch for Info/private Core/MCP playback dependency.
  Both actual STVs' three Info types reviewed; production-DOM one Record/no
  implicit write/read-only confirmation/foreign negatives and public opaque
  async receipt guards pass. Installed080.1; compact080RESULT preserves exact
  limits. Parent080's real owned scheduling row and023physical remain unchecked.

- [x] **WEB-072 - Bounded ordered legacy caption emission.** WP05-003/005
  child; serialized16KiB/one-batch-per-clock, PTS/field/parity/control/FLUSH
  preserved. Actual222715Z no-trace negative additionally proves blank
  post-seek captions; real-bridge30s negative reproduces wrong-epoch flooding.
  Normalize only A53 drain clock to exact producer start; do not rebase
  file-relative Teletext cues. Normal manager223312,16Java bridge/26native
  seek/10GFX and public CC guards pass;72assets/210Java8/14served/20stock verify.
  Actual no-trace CEA223556Z14rows and Teletext223738Z13rows reviewed: legacy
  CC1 visible before/after seek, CC2 correctly blank on channel1-only CEA and
  visible on mirrored Teletext, Off zero alpha, local text0, original STV and
  profiles restored, independent retirement. Atvideo36.670s CEA rows32/34/36,
  versus prior future20s atvideo16.283s/blank post-seek. No trace masking,
  Core/fixture mutation or all708/physical-Safari certification. Compact
  results/WEB-072/RESULT.md and dated p05 report retain scope.

- [x] **WP05-003 — Legacy event-225 bridge.** Required P05 callback adapter
  field scope closes through WEB-072's actual unchanged stock232/SageTV7
  legacy-only CEA/Teletext CC1/CC2/Off, seek/clear and no-trace comparison.
  Complete serialized writes/flags/time units/FLUSH path and negotiation
  remain qualified. Not a blanket all-services/708 or property-present
  physical-peer pass; WP05-005/006 retain those separate requirements.
  Evidence: `docs/parity/p05/REPORT.md`, WEB-072 compact result.

- [x] **WEB-077 - Configurable additional portrait top clearance.** Normal
  manager221742 installs main/app/support/CSS-SW077.1. App setting0..160px,
  default24 additional pixels, live common-stage spacing, persistence/profile
  export/import and old-profile preservation.22profile/4spacing/6mobile-dock/
  4settings/8PWA guards pass in selected Chrome/WebKit scopes.72assets/210Java8/
  14served/20stock hashes verify. Actual iPhone page3 222140Z: stagey83→107→83
  for24→48→24;393x221.0625/16:9, unchanged client/stream profiles. HDMI222229
  reviewed. Synthetic DOM adjustment on real phone, not finger/gamepad proof.
  No restart/Core/Android/publication. Compact results/WEB-077/RESULT.md.

- [x] **WEB-076 - Portrait list Play opens native full-screen video.** Browser
  bounded exact intent/cancellation, stock public exact-source/loaded/no-modal
  read, one ordinary TV from known preview and confirmation before re-enabling
  Play. No dialog dismissal/position reset/Core/MCP/Client Extension dependency
  or replay.9Node/Javaguards/6DOM/8PWA/package72assets210Java8/14served/20stock
  hashes pass. Normal manager214932; actual Chrome/WebKit8rows each pass.
  Actual iPhone220101trusted BLE Play then220123native fullscreen/379frames,
  saved profiles and y59/16:9 preserved; HDMI reviewed. Compact076RESULT.

- [x] **WEB-075 - Portrait iPhone status-bar clearance.** Normal manager213725,
  CSS075.1/SW075.1, unchanged main074.3. Actual phone393x793 stagey59,
  393x221.0625/aspect16:9,24targets44x44/non-scrolling Controls, unchanged
  profiles and HDMI confirm below status icons.6Chrome/WebKit inset/toolbar/
  landscape rows,8PWA,72assets210Java8/embeddedWAR,14served/20stock hashes PASS.
  No restart/Core change/publication. Compact results/WEB-075/RESULT.md.

- [x] **WEB-074 - Portrait STV with native mobile content tabs.** Full-width,
  normally16:9 STV above Controls/Recordings/Guide/Videos. Same24visible44px
  control nodes, no scrolling main deck; searchable independently scrolling
  bounded lists and one exact-local public Watch per explicit Play. Future
  unrecorded airings disabled; no MCP/Client Extension/standalone player/Core
  patch, scheduled-recording POST, saved-profile change or automatic replay.
  Fix stock asynchronous Watch receipts, drawer/tab bounds/hidden focus and
  stage-versus-controls keyboard ownership.6final Chrome/WebKit portrait rows,
  56mobile checks,4landscape/safe-area,2retained-surface/8PWA,Java guards and
  affected policy tests pass. Actual stock232 SageMC6rows each engine pass,
  plus final074.3 WebKit7rows including drawer retirement: presented pictures,
  active rotation, exact profiles and independent retirement; no browser errors.
  Normal-manager3.3.0.20261117.185813 installed074.3;72assets/210Java8/embeddedWAR
  and14served-byte checks pass. Physical phone belongs to WEB023, not claimed
  here. Results/WEB-074/RESULT.md records hashes, negatives, limits/retirement.

- [x] **WEB-070 - Presented-frame confirmation in Test Current Video.** Child
  WP14-002/WEB-023. Reopened15:02Z after logical anchors passed without new
  pictures. A further old-producer negative also failed before correction.
  Client-only new-producer+presented-frame checks now gate forward/restore;
  failed restore keeps ATTENTION/pending and late source events never replay.
  **Completion2026-11-17:** normal-manager155038/main-SW070.3,18P14 each engine,
  8Exit/8PWA/package71assets207Java8/served13/protectedstock20 pass. Actual
  Chromium155329Z/WebKit155503Z four-row runs pass with independent retirement.
  Actual iPhone160250Z playing/160433Z paused trusted BLE tests pass forward
  and restoration/new frames/twoACKs, no pending marker, exact profiles/audio/
  pause state. Earlier1518restore failure remains recorded, not erased by
  later success. Results/WEB-070/RESULT.md and dated DIAGNOSTICS.md retain scope.

- [x] **WP14-002 — Real Test Current Video.** Bounded cadence/buffer/safe pause/
  resume/reversible seek; unsafe short/live/DVD mutation skips with a reason.
  **Acceptance:** Original position, playback/mute and settings are restored
  on success/failure/cancellation; different media receives no stale mutation.
  **Status P14:** COMPLETE_STOCK_FIELD.
  **Evidence:** `tests/browser-p14-smoke.py`,
  `docs/parity/2026-11-17-DIAGNOSTICS.md`, `artifacts/results/WEB-070/RESULT.md`.
  Earlier WEB067 state/ownership completion and15:02reopening are preserved
  in the dated record; final070 new-producer/presentation scope closes1606Z.
  Host negatives prove unknown/rejected/withheld-frame/old-source no-replay,
  not destructive field fault injection. No unrelated matrix rerun.

- [x] **WEB-071 - Safari autoplay guidance audit.** User-supplied Apple article
  reviewed2026-11-17. Existing HLS/playsinline/persistent element/synchronous
  Play gesture/Promise rejection UI already fit documented policy. Add explicit
  muted-success/no implicit mute/no recovery-loop/same-element regression
  coverage:62playback tests PASS. Actual trusted phone Play starts native HLS;
  this is not gesture-free audible playback. No unjustified runtime change,
  native wrapper, silent-audio trick or policy override. `docs/SAFARI_AUTOPLAY.md`
  records official sources, code review and limitations. Continue other tasks.

- [x] **WEB-068 - Payload-free legacy callback observability.** Child of
  WP14-001/WP05. Expose existing native caption authority/queue/event225 counters
  without content/secrets or a new test API. Actual status and a real terminal
  ZIP reproduced omission/retention gaps. Existing state response now piggybacks
  compact metadata; exact-generation last sample survives404, no extra poll.
  **Completion2026-11-17:** manager143952/main-SW068.2,10Java metadata/16P14
  each browser/26recovery/8PWA/package/served13/stock20 pass. Actual Chrome144356
  and WebKit144449 ZIPs retain counters/failure snapshot with valid report hash
  and redaction; callbacks=true/one128-byte negotiation event observed.
  ccStateSeen=false remains unknown. P05 visible legacy/service/style scope is
  NOT closed by a count. See `docs/parity/2026-11-17-DIAGNOSTICS.md` and compact
  results/WEB-068/RESULT.md. No Core/restart/publication or playback change.

- [x] **WEB-067 - Current-video diagnostic ownership and restoration truth.**
  Child of WP14-002. Bind every mutation/restore to exact native session and
  same media or unchanged producer; serialize tests, preserve failed-restore
  marker, never report unconfirmed restore PASS or replay an uncertain seek.
  **Completion2026-11-17:** source replacement/cancellation/failure negatives,
  both-engine16P14 checks and actual completed-recording playing/paused tests
  pass on manager143952. Position/pause/mute/volume/rate and exact saved profiles
  preserved. Failure ZIP and independent UI retirement pass in both actual
  engines. Earlier duplicate-Stop helper error corrected without hiding it.
  `docs/parity/2026-11-17-DIAGNOSTICS.md`, tests/stock-current-video-field.py,
  compact results/WEB-067/RESULT.md. Physical Safari remains WEB-023, not a
  host-browser claim. No automatic seek replay/Core mutation/publication.

- [x] **WP14-001 — Useful parity diagnostics.** Add active subtitle codec/PID/page, resolved CC slots, render owner, queue age, timestamp epoch, DVD cell/drain/SPU/audio state and actual effective transcode mode. Export counters, not media/subtitle content or secrets.
  **Acceptance:** A report distinguishes missing packets, failed decoding, mistimed cues and invisible presentation without exposing Authorization, session keys or share credentials.
  **Status P14:** COMPLETE_STOCK_FIELD.
  **Evidence:** `docs/parity/p14/REPORT.md`, `docs/parity/p14/VALIDATION.md`, `tests/test-p14-support.js`, `tests/P14DiagnosticSupportSmoke.java`.
  **Completion2026-11-17:** stated diagnostic scope passes actual stock status/
  redacted ZIP and current19helper/22Java/10metadata/16each-browser checks;
  `docs/parity/2026-11-17-DIAGNOSTICS.md`. P05 legacy visibility remains separate.

- [x] **WP14-003 — Durable report export.** Provide bounded redacted ZIP reports with hashes, recent tests and failure snapshot, retaining immediate export before Reconnect. Make optional automatic capture default-off and lifecycle-safe.
  **Acceptance:** Reports survive a failed stream without unlimited logs, media payloads, authentication data or stale cross-client content.
  **Status P14:** COMPLETE_STOCK_FIELD.
  **Evidence:** `docs/parity/p14/REPORT.md`, `docs/parity/p14/VALIDATION.md`, `tests/P14DiagnosticSupportSmoke.java`, `tests/browser-p14-smoke.py`.
  **Completion2026-11-17:** actual terminal-failure ZIP before Reconnect passes
  in both engines with retained native metadata/context/report SHA256/redaction;
  default-off and generation ownership negatives pass. External destination/
  spool remains explicitly configured WP14-006, not silently field-approved.

- [x] **WEB-069 - Copy decode-error compatibility recovery.** Child of
  WP03-008/WP12-004. Real original Breakfast Copy fails browser decode3 despite
  known dimensions. Correct the exact-producer one-shot permitted H.264 fallback;
  strict Copy must explain refusal, never silently transcode. Ignore network/
  abort, Pause/autoplay denial and retired callbacks; preserve saved defaults.
  **Completion2026-11-17 14:33Z:** manager141931/main069.1/playback-SW069.2.
 59client/7isolated bridge policy/17real-FFmpeg/16servlet/native protocol/26seek/
  frame-pacing/8PWA/13settings/71assets/207Java8/13served/20stock checks pass.
  Eight actual unchanged-source Chrome/WebKit × HLS/TS × allowed/strict rows
  pass: Chromium one decoded libx264 replacement or explicit refusal; WebKit
  directly decodes Copy without unnecessary fallback. Exact saved browser and
  native configured defaults, fresh frames and independent retirement verified.
  TS141307 old retry loop and corrected harness errors remain recorded, not
  erased. Older callers preserve Copy transport fallback. No Core/restart/
  publication. `docs/COPY_DECODE_RECOVERY.md`, compact results/WEB-069/RESULT.md.
  Parent physical Safari/WAN/all-codec acceptance remains separate.

- [x] **WP13-001 — GFX opcode parity ledger.** Compare draw/image/cache/font/surface/transform/batch handling against the pinned Android code and native server contracts. Implement missing relevant operations instead of silently ignoring them.
  **Acceptance:** Each encountered opcode is implemented, safely negotiated off, or explicitly reported with a reproducer and task.
  **Status P13:** PASS_LOCAL.
  **Evidence:** `docs/parity/p13/REPORT.md`, `docs/parity/p13/VALIDATION.md`, `docs/parity/p13/FIELD_ACCEPTANCE.md`.
  **Completion2026-11-17:** stated local/design acceptance verified against
  current source; see `docs/parity/2026-11-17-LOCAL_RECONCILIATION.md`.
  Parent P13/P14 field-only rows retain their separate requirements.

- [x] **WP13-002 — Preserve startup and recovery.** Keep first-FLIPBUFFER gating, binary crypto handling/old-mode ACKs, serialized replies, generation-safe type-5 retry and cache ownership. Characterize any currently unadvertised ZLIB path before enabling it.
  **Acceptance:** Early UI event/NPE, encrypted-session boundaries, partial packets, retry rejection and shutdown races stay covered.
  **Status P13:** PASS_LOCAL.
  **Evidence:** `docs/parity/p13/REPORT.md`, `docs/parity/p13/VALIDATION.md`, `docs/parity/p13/FIELD_ACCEPTANCE.md`.
  **Completion2026-11-17:** stated local/design acceptance verified against
  current source; see `docs/parity/2026-11-17-LOCAL_RECONCILIATION.md`.
  Parent P13/P14 field-only rows retain their separate requirements.

- [x] **WP13-004 — Full-window and subtitle transforms.** Use one consistent geometry model for UI, video, previews, DVD highlights, bitmap captions and pointer mapping. Respect 3.2.4 mask-versus-geometry separation and OSD translucency.
  **Acceptance:** Menu hide/show, resize, fullscreen, high DPI and Fill/Fit/Stretch do not reintroduce cut-off video or shifted click targets.
  **Status P13:** PASS_LOCAL.
  **Evidence:** `docs/parity/p13/REPORT.md`, `docs/parity/p13/VALIDATION.md`, `docs/parity/p13/FIELD_ACCEPTANCE.md`.
  **Completion2026-11-17:** stated local/design acceptance verified against
  current source; see `docs/parity/2026-11-17-LOCAL_RECONCILIATION.md`.
  Parent P13/P14 field-only rows retain their separate requirements.

- [x] **WP13-005 — Browser input equivalents.** Audit Stop, D-pad repeat/cancel, Back, keyboard entry, browser shortcuts, long-press and touch across overlays/menus. Port behavior, not Android scan-code or API-level implementation details.
  **Acceptance:** No stuck repeat, duplicate selection, browser Back accident or DVD key theft across mouse/touch/keyboard tests.
  **Status P13:** PASS_LOCAL.
  **Evidence:** `docs/parity/p13/REPORT.md`, `docs/parity/p13/VALIDATION.md`, `docs/parity/p13/FIELD_ACCEPTANCE.md`.
  **Completion2026-11-17:** stated local/design acceptance verified against
  current source; see `docs/parity/2026-11-17-LOCAL_RECONCILIATION.md`.
  Parent P13/P14 field-only rows retain their separate requirements.

- [x] **WP13-006 — Visibility and session recovery.** Handle tab background/foreground, sleep/network interruption, bfcache/pagehide, reload and duplicate tabs with session-scoped timers and cancellation. Define browser timer-throttling limits rather than promising Android Service behavior.
  **Acceptance:** A retired tab cannot stop a newer session; return/reconnect restores only the intended state with no stale captions.
  **Status P13:** PASS_LOCAL.
  **Evidence:** `docs/parity/p13/REPORT.md`, `docs/parity/p13/VALIDATION.md`, `docs/parity/p13/FIELD_ACCEPTANCE.md`.
  **Completion2026-11-17:** stated local/design acceptance verified against
  current source; see `docs/parity/2026-11-17-LOCAL_RECONCILIATION.md`.
  Parent P13/P14 field-only rows retain their separate requirements.

- [x] **WP13-007 — Concurrency and telemetry.** Audit main-thread work, media-event priority, image decode, subtitle pumps and server locks. Measure real worker availability; propose GFX OffscreenCanvas/Worker only as separately scoped architecture if needed.
  **Acceptance:** “async” is not called multithreading; diagnostics distinguish configured from observed worker/decoder behavior and retained main-thread tasks.
  **Status P13:** PASS_LOCAL.
  **Evidence:** `docs/parity/p13/REPORT.md`, `docs/parity/p13/VALIDATION.md`, `docs/parity/p13/FIELD_ACCEPTANCE.md`.
  **Completion2026-11-17:** stated local/design acceptance verified against
  current source; see `docs/parity/2026-11-17-LOCAL_RECONCILIATION.md`.
  Parent P13/P14 field-only rows retain their separate requirements.

- [x] **WP14-004 — Configuration import/export and scope.** Audit Android settings transactions/profile behavior and design schema-versioned browser/server profile import/export. Separate client identity, per-session overrides, saved defaults and administrator settings.
  **Acceptance:** Import preview/migration is explicit, unknown keys are bounded, unrelated preferences survive, and interrupted test restoration is recoverable.
  **Status P14:** PASS_LOCAL.
  **Evidence:** `docs/parity/p14/REPORT.md`, `docs/parity/p14/VALIDATION.md`, `tests/test-p14-support.js`, `tests/browser-p14-smoke.py`.
  **Completion2026-11-17:** stated local/design acceptance verified against
  current source; see `docs/parity/2026-11-17-LOCAL_RECONCILIATION.md`.
  Parent P13/P14 field-only rows retain their separate requirements.

- [x] **WP14-005 — Server-side share/mapping equivalents.** Inventory useful SMB media/config/diagnostic workflows. Prefer already-mounted server paths or a plugin-owned authenticated connector; browsers do not receive SMB credentials or directly open smb:// URLs. Keep diagnostic destination independent from the media share.
  **Acceptance:** A security-reviewed design exists before dependencies or writes; read-only media verification never creates files.
  **Status P14:** PASS_LOCAL.
  **Evidence:** `docs/parity/p14/SERVER_DESTINATION_DESIGN.md`, `docs/parity/p14/REPORT.md`, `tests/P14DiagnosticSupportSmoke.java`.
  **Completion2026-11-17:** stated local/design acceptance verified against
  current source; see `docs/parity/2026-11-17-LOCAL_RECONCILIATION.md`.
  Parent P13/P14 field-only rows retain their separate requirements.

- [x] **WP14-007 — Accessible settings and reporting.** Adapt the upstream non-truncating nested dialogs and D-pad focus behavior to the existing Vibe browser overlay. Show relevant decoder/track choices dynamically and preserve focus on return.
  **Acceptance:** Narrow/tall/short windows and touch/keyboard use reach all settings without fake unsupported choices or losing the selected mode.
  **Status P14:** PASS_LOCAL.
  **Evidence:** `docs/parity/p14/REPORT.md`, `docs/parity/p14/VALIDATION.md`, `tests/browser-p14-smoke.py`.
  **Completion2026-11-17:** stated local/design acceptance verified against
  current source; see `docs/parity/2026-11-17-LOCAL_RECONCILIATION.md`.
  Parent P13/P14 field-only rows retain their separate requirements.


- [x] **WEB-066 - Safe MPEG-TS MSE lifetime across replacement seeks** (WEB-020/
  WP03-008 field dependency, closed2026-11-17). Actual pinned1.8 worker flush
  throws attachment-closing errors. Client uses main-thread MSE with worker
  transmuxing retained; public teardown lacks an awaited worker handshake.
  No vendor/Core patch or hidden delay. Failing-before assertion,17TS/55
  playback/13streaming/8PWA/build/package/served13/stock20 pass. Manager125000/
  066.1 installed. Actual Chromium original UK QSV/TS130234Z15rows and QSV/HLS
  130508Z15rows pass new-source/frame/clock/TT/DVB/pause/resume/Off/retirement,
  no JS errors. Full caption matrix continues separately. No user settings,
  recordings, restart/publication changes. Evidence: docs/MPEGTS_MSE_LIFETIME.md,
  docs/parity/2026-11-17-ACCEPTANCE.md; results/WEB-066/RESULT.md.

- [x] **WEB-065 - Acknowledged explicit Web Client exit** (WEB-023 dependency,
  closed2026-11-17). Actual iPhone old beacon leaves native UI alive>90s; current
  client captures one exact-session bounded Stop, reports confirmed/unconfirmed
  cleanup, never replays unknown input, and generation-guards late replies.
  Pagehide retains best-effort beacon. Failing-before regression,8exit cases
  with rejection/no replay/late-success isolation,26recovery/8PWA/build/package/
  served13/stock20 pass. Normal manager123311/main-SW065.1 installed. Actual
  phone123854Z production X/Exit confirms Stop/no assigned media/exact profiles;
  independent123936Z0recordings/UI/clients. No Core/restart/publication.
  Evidence: docs/parity/2026-11-17-ACCEPTANCE.md; results/WEB-065/RESULT.md.

- [x] **WP07-001 — Capability and role gate** (P07, closed2026-11-17).
  **Acceptance:** Captured stock negotiation selects the native DVD path only
  with its backend; ordinary SageMC browser input remains functional.
  **Status:** COMPLETE_FIELD_AVAILABLE. Current111206 actual phone122221Z
  trace contains stock GET INPUT_DEVICES/VIDEO_CODECS/PUSH_AV_CONTAINERS;
  replies are IR,KEYBOARD,TOUCH,TV / MPEG2-PS, native role enabled, first GFX
  frame complete. Six native INITs/178,063,360pushed bytes plus current video
  and SPU packets prove the selected PS consumer, not capability labels alone.
  Actual1140trusted BLE Down/native5 and WEB-049 mouse/timeline input preserve
  SageMC controls. Capability-off and exact TCP negative gates remain covered
  by focused protocol tests.20stock hashes unchanged. Current role defaults
  on because its A/V/SPU backend now exists; old P07 opt-in instructions are
  historical. Evidence: docs/parity/2026-11-17-ACCEPTANCE.md and p07 reports.

- [x] **WEB-064 - Bound native DVD terminal EOS acknowledgement.** Closed
  2026-11-17 on normal-manager111206/playback064.1. Failing-before protocol
  and finite-tail regressions,55playback tests, protocol/TCP/SPU6/FFmpeg6,
  affected browser/PWA/package/served/stock gates pass. Actual Chrome/WebKit
  terminal ACK once/polls retire; actual iPhone stock-native AND optional
  natural EOF produce a new decoded menu. Physical optional angle1/2/3/1
  matches newly decoded RGB branches; terminal ACK1/polls1712→1712. Exact
  browser profiles/captions and four public options/original hook restored;
  no bookmark/Core change. Evidence: docs/parity/2026-11-17-ACCEPTANCE.md and
  artifacts/results/WEB-064/RESULT.md. Native stock angle-only limitation,
  all-disc/drift/WAN/acoustic requirements remain separately open.

- [x] **WP01-004 — Exercise actual vendor playback** (P01, generated-media
  actual MSE start/advance/Pause/resume acceptance),2026-11-17. Real stock232
  Chromium uses pinned mpegts.js1.8.0 and hls.js1.7.3, actual loaders/presented
  frames/buffered media, held Pause and resumed output. MPEG-TS has a real
  worker MediaSourceHandle; HLS40main-thread appends/3,446,646bytes. No mocked
  player or inference from a loaded script. Both exact contexts retire and no
  settings/Core change. Compact artifacts/results/WEB-020/REAL_VENDOR_MSE.md
  retains asset hashes, reproduction, observations and false-oracle correction.
  Historical unavailable docs/parity/p01/evidence/external-preflight.json stays
  historical; this completion does not certify physical iPhone/WAN playback.

- [x] **WP08-002 — Physical audio-stream identity** (P08, depends P07),
  closed2026-11-17 to its supported multi-language-stream acceptance. Wire
  AC3/LPCM/MPEG/DTS selector validation remains explicit; unsupported values
  preserve the accepted stream instead of silently choosing a UI ordinal.
  Real FFmpeg two-tone conversion and actual stock232/iPhone English1000Hz/
  Spanish440Hz/English, SPU/chapter Spanish retention and ordinary Audio Change
  pass. The latter uses stock FLUSH and new consumer within2156ms; captured
  439.967Hz proves physical HDMI identity. No all-codec-disc or no-FLUSH claim.
  Original local evidence: docs/parity/p08/REPORT.md, VALIDATION.md and
  FIELD_ACCEPTANCE.md. Current compact evidence: artifacts/results/WEB-063/
  RESULT.md and artifacts/results/WEB-014/REAL_DISC_ACCEPTANCE.md.

- [x] **WP08-003 — Browser-compatible output** (P08, depends P07),
  closed2026-11-17 to software plus an available physical encoder acceptance.
  Real FFmpeg6/6 produces H.264/AAC and passes PAL/still/audio-only/drain;
  stock232 QSV output plays through actual Safari Native HLS and both host
  engines, including new chapter/title epochs. Encode-only/software decode/
  software filters are labeled separately, never called full-GPU. Unavailable
  vendors remain untested. Original p08 REPORT/VALIDATION/FIELD_ACCEPTANCE and
  current WEB-063/RESULT.md, WEB-014/REAL_DISC_ACCEPTANCE.md retain evidence.

- [x] **WEB-063 - Independent DVD audio and subpicture selectors** (WEB-014
  dependency),2026-11-17. Old focused regression demonstrably failed because
  type1 overwrote audio choice; accepted audio is now independent of last-wire
  diagnostics. Invalid selector preserves it, FLUSH retains it, INIT resets it.
  Protocol/native TCP/SPU6/real-FFmpeg6 pass; normal manager094759 installs
  byte-verified candidate with20stock files unchanged. Chrome AND WebKit pass
  13affected live DVD rows each. Actual iPhone101110Z passes9rows: English/
  Spanish HDMI tones, actual SPU/Spanish retained, chapter/new frames/Spanish
  tone439.948Hz, English restore, title2 and Stop/replay; profiles unchanged.
  Browser cannot recover a PS selector discarded before single-AAC conversion;
  bounded correction belongs to Web MiniClient adapter, not Core/Extension/MCP.
  `artifacts/results/WEB-063/RESULT.md` owns scope, hashes and test-oracle notes.

- [x] **WP08-001 — PS/PES boundary handling** (P08, depends P07). Closed to
  its stated generated menu/moving-title acceptance2026-11-17, not all-disc
  parity. Real FFmpeg6/6 and native TCP/protocol cover split/queued input,
  distinct title/cell epochs and no-FLUSH drain. Stock232 Chrome/WebKit and
  actual Safari show decoded menu/feature/new root; WEB-060/061 compact results
  plus WEB-014/AUTHORED_AUDIO_TITLE_STOP.md retain actual frame/audio proof.
  No VOB concatenation, modified Core or normal-playback MCP dependency.

- [x] **WEB-062 - Honest bounded optional-DVD action acknowledgement.**
  Actual BLE Start Feature starts moving18.68s/433frames but UI says action
  unavailable; optional loopback uses a100ms read limit even for user actions
  that queue behind the navigator lock. Keep negotiation fast on media reader,
  allow a bounded action-only reply window on HTTP worker and never retry a
  mutating POST. Distinguish unknown acknowledgement from explicit rejection,
  preserve load/nonce guards, test delayed HTTP and actual save/resume/control
  feedback on phone. Optional Extension remains optional; no Core change.
  **Closed2026-11-17:** manager083756/11contract/20experience/affected browser,
  package/13served/20stock gates PASS. Actual BLE085230five controls return
  accepted feedback; Save7724ms/Resume7941ms/absence restored. Immediate second
  Start is acknowledgement only, not settled replacement-picture proof.
  Exact browser profiles/public flags/hook restored. Compact
  artifacts/results/WEB-062/RESULT.md retains evidence and boundaries.

- [x] **WEB-060 - Reuse native DVD decoder after a completed cell without FLUSH.**
  Optional Start Feature really presents the90s title, then stock VM returns
  to ROOT/SPU while the old feature remains on screen.073006readback: no native
  failure, completed180segment producer, same DVD generation5,2.8MiB queued new
  menu PS,19020drain polls and no active consumer. After a fully drained cell,
  stock can push the next cell without FLUSH; buffer resets its EOF/drained
  bookkeeping but the bridge keeps the ended HLS consumer. Browser JS cannot
  decode PS bytes stranded inside its native adapter; this owning Web MiniClient
  boundary needs an internal new consumer epoch, not Core/FFmpeg changes.
  Roll only on proven previous input+decoder drain before new real bytes,
  preserve metadata/clock/queued input, reject stale reports and qualify actual
  titleEOF→new decoded menu plus native/optional SPU/navigation. Unit/TCP/Java8/
  package/stock proof and actual Safari required. Preserve073006raw failure.

  **Closure2026-11-17:** Actual optional EOF082525PASS: generation10→11, continuations5→6, native FLUSH remains4, NEW decoded ROOT/highlight/no error. Native080600EOF and082146five DVD rows pass; protocol/real FFmpeg6/6/SPU/wire/startup/seek26/packaging/stock20 pass. See results/WEB-060/RESULT.md. Optional acknowledgement issue is separate WEB-062; all-disc scope is not implied.


- [x] **WEB-061 - Align DVD highlights using authored picture geometry.**
  User observes the ROOT yellow box above its text. Proven owning Web adapter
  error: MiniDVDPlayer INIT1 is display aspect16:9, not PAL. DvdSpuSession uses
 576canvas over actual720x480NTSC, compressing its authored100..140Y upward.
  Derive grid height from real MPEG-2 sequence raster with split-header/source
  reset/cell-preservation tests; PAL/NTSC must work for both display codes.
  Keep authoring/Core/FFmpeg unchanged. Rebuild/install through manager, then
  verify actual first/other menu highlights and subtitles on iPhone, alongside
  affected060DVD/stock gates. Do not stop after this dependency.

  **Closure2026-11-17:** Actual first/second menu geometry and5-row native DVD feature/SPU/Off/chapter/root acceptance pass on normal manager081414. Source raster720x480, emitted canvas720x480, yellow boxes82,100..638,140and82,148..638,188. SPU6/6/protocol/TCP/FFmpeg6/6/package/served/stock20 pass. See results/WEB-061/RESULT.md; no authoring/Core change or all-disc claim.

- [x] **WEB-022 - Warm-resume CEA stability follow-up.** One earlier real fixture
  run timed out waiting20s for visible CEA; its exact cause was not established.
  Corrected current startup/manual selection and exact-UI handling pass a
  full run plus additional64s/12s/47s seeks with CEA, paused Apply and resume.
  Preserve the compact earlier failure and minimum raw timing evidence; do not
  call repeated passes proof of a root cause. Repeat targeted cold/warm resume
  without extra logging before broader caption certification. No Core changes.
  **Actual phone2026-11-17:** restored1000kbps after paused700kbps Apply,
  exact original profile retained; one public Play followed by50samples/10s
  shows41caption samples after normal first-cue wait,235presented frames and
  9.83s advancement. Fixed248:355.84375columns, updating76..84s PTS, no media
  error/source replacement. This closes the previously skipped physical warm
  row, not proof of the historical intermittent timeout's exact cause. See
  results/WEB-023/ESP32_PHYSICAL_CONTINUATION.md; no extra runtime logging/Core.

  **Closure2026-11-17:** Targeted actual cold/30s-seek and warm-after-quality rows pass without extra runtime debug logging:60/60cold captions and50warm samples/41visible captions/235frames/9.83s/unchanged source and exact profiles. Historical intermittent timeout's cause remains unproven, explicitly preserved in results/WEB-023/ESP32_PHYSICAL_CONTINUATION.md; passing repeat rows are not claimed root-cause proof or all-caption certification.


- [x] **WEB-059 - Native Safari DVD generation starts before its real buffer.**
  Actual subtitle Toggle replaces the DVD source, selected0, ready4/8frames,
  no codec error,174completed segments and buffered4.0..86.9s, but currentTime0
  never advances. Correct the fresh native-HLS/DVD startup to its observed first
  playable range once (small bounded initial gap only), not guessed Core time,
  producer restart or all-playback seek. Preserve Pause/explicit resume/stale
  generations and normal ongoing/ordinary sources. Unit negatives, native-HLS
  browser gate, normal-manager install/stock proof, actual SPU on/off/chapter/
  return and059/058 physical closure. Raw065843/070146diagnostics retained.

- [x] **WEB-058 - Completed native DVD menu must not show endless buffering.**
  Actual iPhone/native HLS with optional Extension off displays the authored
  selectable menu but covers it with Buffering after its finite cell completes.
  Enter20 still starts the moving feature. Qualify only fresh exact-generation
  native menu truth, completed producer/ENDLIST and an actually decoded picture;
  preserve genuine feature/unknown/stale-menu stalls, autoplay/pause and input.
  Client-only bounded feedback fix, regression negatives, package/served/stock
  proof and actual-phone menu→feature→menu retest; no Core or inferred playback.


  **058/059 closed2026-11-17:** normal manager070742, main058.1/playback059.1,
  actual native Safari5row DVD gate PASS with Extension off, subtitle restored,
  exact profiles/Core unchanged.52unit/22DVD DOM/26recovery cases and package/
  served proofs. Compact owning058/059RESULT.md retains exact boundaries.

- [x] **WEB-049 - STV seek cursor before video readiness.** User confirms048
  improves playback but STV cursor still waits behind a spinner then jumps.
  User explicitly requires BOTH SageMC and the unmodified stock SageTV STV.
  Verify their actual position markers (SageMC white handle; stock themed
  marker), not only the filled progress edge. Observe normal timeline taps
  separately from Time Scroll selection: both STVs can deliberately pin the
  selection to TimeScrollTime until committed/cancelled. No STV edits or
  SageMC-only pixel/coordinate workaround in production.
  Measure actual tap-to-native cursor/frame separately from new video. Inspect
  native media-reader/clock blocking during stream preparation, not only GFX
  backlog. Prefer client correction; never fake a confirmed cursor using guessed
  STV coordinates. If the owning Web bridge blocks stock clock queries, bound
  that production defect there without Core changes. Preserve exact accepted
  target, latest-seek/source-generation ownership, pause intent, failure
  recovery, captions and old-client compatibility. Test delayed startup, rapid
  forward/backward supersession, stop/source change, stale browser reports and
  failure; actual stock232 WebKit cursor timing plus affected playback gates.
  Physical phone acceptance remains distinct. User2026-11-15 gives standing
  exact iPhone test-stop permission, superseding initial keep-playing answer;
  independent recording/other-client guards remain mandatory.
  **Available checks2026-11-15:** normal manager123049, native seek26
  race/failure/real-TCP checks pass. Actual stock232 host WebKit touch:
  SageTV7 markers569/497/496ms versus new video1687/1529/1367ms; SageMC white
  markers1011/836/938ms versus2058/2163/4970ms,30/60/10s. All6 markers precede
  video, exact anchors/full QSV/advancing playback/pause pass; stock test
  restores original SageMC. Native/frame-pacing/package/served assets and
  fresh CEA startup/30s seek/pause pass. These are host-browser checks, NOT
  physical iPhone/WAN acceptance or proof of a universal speedup. Keep this
  final phone acceptance open; meaningful evidence in results/WEB-049.
  **Actual phone2026-11-16:** trusted user Nightline taps reproduce native
  SageMC spinner/late white marker in HDMI; canonical synthetic90s fixture
  marker~0.56s is not that reproduction. HTTP input ACK remains~10–22ms.
  Follow-up acceptance-clock trace receives a pending target only19ms after
  adapter acceptance: inspect delay BEFORE acceptance, not just event delivery.
  Parent dependency MCP-THREADS-001 adds bounded authenticated thread readback;
  no Core edits or production MCP dependency. Browser-local native seek pending/
  accepted/presented state correction passes19 unit groups and four viewport/
  engine rows locally, NOT installed and NOT proof of native cursor correction.
  **Installed/actual phone follow-up:** manager133942/experience049.2 served
  proof passes. MCP21 snapshot identifies SageMC legacy artwork linkage under
  UI lock; owning SAGEMC-ART-001 installs0.1.1 through normal manager, no Core/
  layout/key change. Same-phone synthetic Nightline tap: actual white marker
 670ms, new frame2761ms, exact1267838ms accepted/full QSV. Native backward/stock
  phone and trusted-finger retest remain; do not close from this single row.
  Compact results/WEB-049/IPHONE_TIMELINE.md owns before/after evidence.
  **2026-11-17 real BLE backward row:** trusted pointerdown to actual white
  handle516ms, new-source first frame1758ms/conservatively moving3075ms;
  accepted15452ms/fullQSV/unchanged profiles. Explicit Info24 setup, no fake
  marker. Original trace cleanup verified; stock phone row continues next.
  Updated unchanged stock-STV host-WebKit touch comparison also passes6rows:
  marker520/523/775ms before video1726/1664/1967ms,0timeouts, original SageMC
  restored. This is not the missing actual-phone stock/backward retest.


  **Closed available WEB-049 scope2026-11-17:** both actual-phone BLE marker
  rows now pass (SageMC516ms, stock502ms before new video). Original SageMC
  restoration independently verified via captions.get after Home. Exact saved
  profiles unchanged; finger-specific/WAN acceptance stays with023/037, not an
  unsupported physical claim. See compact IPHONE_TIMELINE.md.

- [x] **WEB-057 - Physical keyboard Enter/Space on the MAIN stage (2026-11-17).**
  Exact BUTTON/A tag matching corrects /BUTTON|A/ also matching MAIN. Baseline/
  corrected Chromium+WebKit14rows,17portable/12mobile input groups and22affected
  Exit/settings/touch/PWA browser rows pass. Build71assets/207Java8classes;
  normal manager3.3.0.20261117.060221 installs,13served files byte-match and
  20protected stock files remain unchanged. Actual852x393standalone phone
  loads main057.1, trusted BLE Enter sends command20 and enters Settings;
  original saved profiles unchanged. Explicit DOM focus is a setup aid, not
  a physical finger claim. Compact results/WEB-057/RESULT.md. Stock-STV/DVD
  continuation belongs to049/023, not a reason to leave this bounded fix open.

- [x] **WEB-056 - Calibration actions visible on iPhone landscape** (2026-11-16).
  Parent023. Actual HDMI and focused DOM reproduce Play below viewport
  (y380.8+44px). CSS-only flex/video sizing preserves44px actions/safe areas
  and bounded status.20ready/error Chrome/WebKit layout,8phone-usability and
 8PWA rows pass. Normal manager145647/CSS-SW056.1 installed;71webassets/
 207Java8classes/13servedassets match and20protected stock hashes unchanged.
  Actual852x393 phone:all5actions visible44px; user taps Play, calibration
  time6.19→8.28 advances, offset0/saved profile unchanged. This closes layout,
  not acoustic A/V, physical portrait or all023. Offline analysis of the saved
 12s capture finds5impacts with audio100–135ms ahead of red line, capture-path
  calibration unknown: retain compact analysis and original failure comparison,
  do not auto-adjust user offset or certify sync. Phone access remains paused.
  Evidence: artifacts/results/WEB-023/CALIBRATION_LAYOUT.md and
  CALIBRATION_CAPTURE_ANALYSIS.json. No Core/175/185/Android/publication change.

- [x] **WEB-037 - Home-Wi-Fi SageMC redraw follow-up** (2026-11-16): user
  reports the symptom looks fixed following second update037.3/manager055735.
  First037.2 was explicitly insufficient; preserve both outcomes. Finite-poll
  physical trial and affected host/package/stock checks are recorded in
  artifacts/results/WEB-037/IPHONE_REDRAW.md. Remaining037 cellular/VPN and
  WEB-049/023 acceptance stay open; no independent final phone reinspection,
  long-run certification or publication claimed.

- [x] **WEB-055 - Optional Client Extension DVD integration.** Depends on051;
  reuse existing negotiated owned-DVD navigator, no new navigator/private Core
  events or required MCP. Qualify Web Client participation, per-load/source/UI
  ownership, explicit opt-in, menus/title/chapter/seek/quality where supported,
  captions/teardown and missing/off/stale-extension native fallback. Stock232
  Linux affected physical gates required; do not claim all-disc/Windows parity.
  **User clarification:** Client Extension is always optional: missing, off,
  incompatible or failed service retains existing native Web playback/controls.
  Share reusable backend capabilities/contracts with Android through their
  owning FFmpeg/MIM or Client Extension plugin, not a dependency on Web Client.
  Do not duplicate navigators, transcoders or provider services in browser code.
  **Scoped completion2026-11-15:** manager042532/web055.5, actual Chrome043331Z
  and WebKit043448Z each pass17 rows, settled frame/cue timing, Off, exact
  bookmark/hook/options/profile restoration and native fallback.7 optional
  contract negatives retain prior proof.5 SPU/native clock/wire/input/PWA/DOM/
  package/13-assets/stock20 checks pass. Details and failures corrected in
  `artifacts/results/WEB-055/BROWSER_ACCEPTANCE.md`; raw retires recoverably
  except one minimum unresolved read-only test-network observation. Physical
  iPhone/Windows/all-disc certification and broader WEB-020/021 stay separate.

- [x] **WEB-050/051/052/053/054 implementation and host-browser scope
  complete2026-11-15.** Existing compact results retain actual native wire,
  BOTH stock/SageMC timeline markers before new video, versioned state/seek
  custody, bounded source previews/current-source invalidation/full GPU,
  diagnostic ZIP/redaction and actual measured adaptive down/up with six
  healthy/transient/default-off negatives in Chrome153/host WebKit.17 policy/
 47 playback/four production-DOM viewports and affected PWA/mobile checks pass.
  Current physical iPhone acceptance remains WEB-023/037/049 and the user-owned
  docs/IPHONE_HDMI_ACCEPTANCE.md, not falsely completed by headless browsers.
  WEB-055 title-SPU timing continues independently; no broad matrix replay.

- [x] **WEB-051 - Versioned stock-compatible playback state.** Parent: user's
  approved plugin-experience batch2026-11-15. Extend existing MiniClient API,
  not Core/MCP or a second playback owner. Expose source generation, requested/
  accepted/displayed positions, pending/error state, seekable bounds/live edge
  and producer readiness with explicit unknown values. Guard stale requests,
  supersession, source changes, paused playback and failed preparation. Test
  actual native wire plus stock232 and old callers.

- [x] **WEB-050 - Responsive local HTML5 timeline.** Depends on051. Provide
  accessible touch/keyboard scrubbing with immediately visible REQUESTED
  position distinct from confirmed/decoded positions, live-edge/seek bounds,
  cancellation and latest-intent ownership. Do not draw guessed positions over
  stock/SageMC graphics. Integrate into the existing long-press controls and
  preserve native STV controls. Verify both STVs and browser lifecycle.

- [x] **WEB-054 - Per-stage playback troubleshooting.** Depends on051/050.
  Extend current diagnostic/statistics surfaces with input request, acceptance,
  producer readiness, browser attach and presented-frame timing, source-owned
  bounded event history and clear stalled-phase labels. Preserve redaction;
  distinguish measured stages from unavailable stock UI processing timestamps.

- [x] **WEB-052 - Network-aware quality guidance/adaptation.** Depends on051.
  Reuse existing quality Apply/FFmpeg-MIM path. Default off automatic changes;
  expose useful recommendations and opt-in bounded downshift with hysteresis,
  cooldown, cancellation, explicit saved-versus-effective settings, source/
  pause/caption preservation, no unsupported DVD/Copy mutation or restart loop.
  Test fast/slow delivery, transient stalls and stale-source/lifecycle cases.
  Latest user2026-11-15 permits a temporary second producer for handoff, not
  a permanent rendition ladder. MIM/owning producer prepares it, retains old
  until exact client presentation acknowledgement, then retires old; bounded
  admission/timeout/abort must preserve old on failure. Supersedes earlier
  break-before-make requirement. Evaluate existing Placeshifter rate-control
  pipe for proven one-encoder adjustment where supported. Current installed
  manager170738 now implements bounded handoff1 and optional recovery1. Real stock232 host-WebKit
 165333Z presentation ACK and165632Z explicit-abort restoration pass with
  captions/full GPU/position/settings;46 Java lifecycle checks pass. These are
  not physical phone/native Safari/WAN or Android acceptance. Current two-way
  policy has51 handoff/10 options/13 policy/47 playback/four viewport checks;
 171545Z actual700->900 recovery after real60s cooldown, CEA/full QSV/frame ACK/
  saved ceiling passes.173044Z abort restoration also passes on that build.
  Physical phone/WAN and shared Android atomic seek/consumer gates remain open.

- [x] **WEB-053 - Scrub previews and chapter/Comskip markers.** Depends on050/
  051. Reuse existing media/commercial/disc metadata and supported FFmpeg/MIM
  provider capabilities. Add bounded cached previews without duplicating its
  process/hardware owner. Verify timestamps, cache invalidation/resource limits,
  missing-provider behavior and no arbitrary-path access; do not fabricate
  chapters/markers when unavailable. Document/qualify owning-provider additions.
  Shared FFmpeg24 lease consumer is now installed as manager013345: explicit
  opt-in scrub INPUT,192x108/32KiB,16images/512KiB, one request/no polling,
  no preview-time seek/extra A/V stream; source/seek/quality/STOP retire leases.
  Local18 Java preview/16 policy/four viewport/PWA gates pass, actual Chromium
  source image/coexistence/full-QSV/quality recovery passes. Actual WebKit
  source preview/recovery and BOTH-engine abort/native timeline/DVD fallback/
  diagnostic gates also PASS. Physical phone acceptance follows separately.


- [x] **WEB-050..055 browser-first affected acceptance** (physical parents
  remain open): stock232 normal-manager013345/WARc12694f8/package8eeccb72.
  BOTH actual Chrome153/host WebKit pass captioned full-QSV startup/local seek,
  source40s image/no extra playback stream,1000->700->900 actual cooldown/
  presented ACK/settings, explicit candidate abort/original restoration,
  native stock AND SageMC marker before new video, optional DVD contract/menu/
  production action/restoration/native fallback and redacted diagnostic ZIP.
  Local unit/production-DOM/mobile/PWA/recovery/caption/Teletext/DVB/ordinary
  subtitle checks pass. Final20 stock hashes/zero activity/encoders verify.
  Scope and test-harness failures are preserved in compact WEB-050/052/053/
  054/055 reports; no physical iPhone/WAN/Windows/all-disc or publication claim.
  User-owned phone HDMI testing is next; no remaining failed host gate.

- [x] **WEB-052 bounded recovery sub-gates** (parent stays open): manager170738
  on stock232 advertises recovery1 separately; legacy /quality remains down-only.
 51 handoff/10 option/13 policy/47 playback/four portrait/landscape DOM rows pass.
  Actual host-WebKit171545Z1000->700->900 after actual60s cooldown with real
  frame ACK/CEA/full QSV/saved ceiling and pause passes;173044Z exact abort/
  original-playlist restore passes. Explicit recommendations are synthetic,
  not measured WAN.171302Z inspection stall is retained honestly in compact
  results, not recast as a passed run. No physical phone/Android/release claim.

- [x] **WEB-052 bounded-handoff implementation sub-gates** (parent stays open):
  manager163819 installed through SageTV on stock232.46 blocked-producer Java
  checks,47 playback tests (including native metadata resume/stale callbacks),
 26 native seek,9 state and11 quality-policy groups pass. Real host-WebKit
 165333Z1000->700kbps switch uses actual presented ACK;165632Z withheld-ACK/
  explicit abort restores original playlist/relative position/CEA and pause.
  No physical phone/WAN, two-way adaptation, Android or universal seamless claim.
  Compact results/WEB-052/PROGRESS.md records hashes and corrected test oracles.

- [x] **WEB-048 - Timeline tap/seek responsiveness.** User clarified STV,
  not the HTML slider, then approved exact Nightline interruption. Reproduced
  stock232/SageMC input ACK63..120ms/new video6.755s/~10s. Browser drain and
  expanded read-ahead trials rejected: sustained34k commands/53s delay.
  Final048.2 negotiates renderer-completed FLIP replies in the owning Web
  plugin; original4096/8MiB bounds, independent media/input locks,1500ms limit,
  close wakeup and legacy compatibility preserved. No Core/MIM changes.
  Installed normal manager3.3.0.20261115.034144,70 assets194 Java8 classes/
  11 served assets/20 stock hashes PASS. Both real stock browser runs pass
  11 rows: actual forward30/60/back10/post-redraw20s canvas taps,45s paused
  native redraws and pause/resume; targets accurate/new advancing sources,
  queue0–65/zero timeouts. WebKit first frames2.149–2.659s vs Chromium
  1.469–4.142s; no instant/universal speed promise. Fresh WebKit CEA startup/
  new30s seek, probe reuse/full QSV decode/filter/encode and pause/resume pass.
  Focused pacer/native-wire/protocol/recovery/startup/auth and two-engine
  renderer/orientation/input gates PASS; no unrelated matrix replay.
  Canonical-fixture setup/TimeScroll-toggle/EOF/owner/teardown helper failures
  corrected and rejected, never counted as production passes. Own UI/encoder
  stopped/bookmark cleared. Compact results/WEB-048/RESULT.md supersedes
  PROGRESS checkpoint; raw recoverably retired per root cleanup ledger.
  Physical phone inspection lists0 pages; iPhone/WAN acceptance stays023/037.
  No commit/publication; include untracked new source/tests before a future
  authorized commit and regenerate its tracked-source manifest.

- [x] **WEB-044 - Shorter decodable HLS startup segments.** User authorizes
  additional startup work and phone test stop. Actual1.001s local transcode
  segments vs3.003s; Copy/DVD pipe/concat/TS preserved. Normal stock232 manager
  3.3.0.20261115.021832 installed without restart; full GPU WebKit cold/repeat/
  stable first-frame4.669/1.762/1.815s. Synthetic160ms/4Mbps delivery sustains30s/
  912 decoded frames/zero reported drops, first frame2.374s. Initial401 was
  test-interceptor auth, corrected without production/security changes.34
  command/43 playback/32 core/34 architecture/18 caption/stock-state, streaming13,
  recovery26/PWA8/build/package/11 served assets/20 stock hashes PASS. Actual
  CEA startup/30s seek and pause/resume/cache-hit/full-GPU pass. Physical iPhone/
  audible/WAN acceptance stays023; no unrelated matrix/publication. Compact
  results/WEB-044/RESULT.md; resolved owned raw retires to root deleteme.
- [x] **WEB-045 - Reuse reliable completed-source metadata.** Bounded64-entry
  embedded metadata cache with source/tool identity,8KiB edge fingerprints,
  post-read mutation guard and cloned tracks. Fresh sidecar/service inventory
  per call; no active/remote sample/failed probe reuse.10 identity/isolation/
  invalidation/race/LRU tests and installed warm hits/CEA/seek PASS. Cold531ms,
  warm82/121ms,49ms after seek observations. No persisted settings/database
  or source changes. Installed/evidence shared with044; no false universal gain.
- [x] **WEB-046 - Reduce readiness-to-player overhead.** Bounded serialized
  startup100ms discovery/metrics cadence, existing late250ms/steady200ms,
  45s deadline/reserve/recovery preserved. Ready-to-attach12/32/11ms and library
  wait0ms measured; existing parallel library loading retained. Per-phase
  diagnostics added to Video information/stats. Affected playback/cancellation/
  recovery/PWA/real WebKit gates PASS with044. No server protocol/Core change.
- [x] **WEB-047 - RAM staging evaluation.** Two bounded actual GPU comparisons:
  disk1s890/875ms vs existing RAM891/875ms, no useful first-file benefit. Retain
  production disk; no tmpfs/memory/container changes or unbounded RAM EVENT
  output. Exact generated remote roots cleaned. results/WEB-047/RESULT.md;
  source/settings/fixtures preserved, raw comparison retired with044 closure.

- [x] **WEB-043 - Measure and correct QSV HLS startup.** User authorized the
  fix and exact Nightline test interruption. Installed through stock232 plugin
  manager as3.3.0.20261115.013709, without restart. QSV forced-I frames were not
  suitable HLS IDRs: same-command GPU A/B isolates forced_idr=1; actual installed
  command now contains it. First segment34.034s/one keyframe becomes3.003s with
  keyframes at0.021/1.022/2.023s. Host WebKit first/repeat/stable first-frame
  samples8.069/22.331/8.984s before,4.787/1.956/2.902s after; single samples,
  not a universal speed guarantee or proof every prior delay was encoding.
  Full GPU decode/filter/encode,8s advancing video/zero reported dropped frames,
  visible fixed-width CEA before/after a real30s seek PASS.30 command/scope,
  34 architecture,18 caption-selection/stock-state, Java8/build/package/ten
  served assets/20 protected stock hashes PASS. Copy/TS/Software/other encoders
  unchanged; current DVD QSV/fallback command assertions PASS, not a new full
  disc matrix. Physical iPhone native HLS remains WEB-023: paired Wi-Fi sees
  no Safari page, so no physical speed claim. No tmpfs/Core/MIM binary/settings/
  other-server change, publication or commit. All owned UIs/encoders retired.
  Compact results/WEB-043/RESULT.md and CANDIDATE.md retain evidence/hashes;
  resolved task-owned raw captures retire recoverably to root deleteme.

- [x] **WEB-042 - SageMC native-menu rendering.** User confirms landscape fix
  after stock232 manager3.3.0.20261115.004318 installation (mainJSweb042.1,
  CSS041.1). Bounded16-size history corrects retained/delayed screen surfaces;
  original handles/metadata, small targets and textures preserved. Synthetic
  old failure/new pixel pass in both engines; focused renderer/orientation/
  layout/recovery/DPI/phone/PWA/unit/package pass. Real stock232/host WebKit
  Options popup fully drawn after rotation; physical acceptance is the user's
  confirmation, not an invented automated phone capture.10 served assets/20
  protected hashes unchanged, no restart/Core/settings changes. Compact record
  artifacts/results/WEB-042/PROGRESS.md retains reproduction/results/hashes;
  corrected raw evidence retires recoverably. WEB-037 timing stays separate.

- [x] **WEB-041 - Two Android-grouped columns above/left of gear.** Four
  diagnostics/info/test/stats above gear, Aspect/Video/Audio/CC left; all44px
  visible/hit-tested, no scrolling under gear. Eight geometry/four high-DPI/
  56 mobile/eight PWA rows/build/package pass. Stock232 manager183215 installed,
  ten served assets/20 protected hashes match; no restart/Core/settings edits.
  Phone refresh required, not physical touch acceptance. Compact results/
  WEB-041/RESULT.md;040 Back gap retained, WEB-037/media scope unchanged.

- [x] **WEB-040 - Back one column left with empty arrow gap.** Back x+44=Left
  x; bottom Left column blank before Down. Narrow portrait reserves four rows.
  Eight geometry/four high-DPI/eight PWA rows pass; combined041 package installed
  stock232183215/ten assets/20 stock hashes verified. User's subsequent041
  request supersedes single-column tools, not Back spacing. Compact results/
  WEB-040/RESULT.md and WEB-041/RESULT.md. No physical phone claim/restart.

- [x] **WEB-039 - Bottom gear, single-column tools and Back/D-pad alignment.**
  Gear first in bottom band; eight original tools open in one column above it,
  scrolling only that column when needed. Back aligns with Left arrow in
  landscape/wrapped portrait;44px targets, focus/parent return and desktop
  restoration preserved. Eight geometry/four high-DPI/56 mobile/eight Exit/
  eight PWA rows, syntax/build/package pass. Stock232 manager142917 installed;
  ten served assets/20 protected hashes verified, final zero recordings/UI/
  clients. No restart/Core/settings changes. Emulation is not physical iPhone
  acceptance: refresh/reopen required. artifacts/results/WEB-039/RESULT.md;
  WEB-037 rendering backlog and unrelated media matrices remain separate.

- [x] **WEB-038 - Collapsible phone tools gear.** Default left rail to one
  gear, tap again hides eight original tools;44px, portrait column/compact
  landscape grid, Escape, parent focus and desktop restoration preserved.
  Eight geometry/four high-DPI/56 mobile/eight Exit/eight PWA rows pass;
  70 assets/190 Java8/embedded WAR/catalog pass. Stock232 manager132449
  installed after independent zero activity;10 served assets/20 protected
  stock hashes verified, no restart/settings/Core changes. Actual phone
  discovery unavailable before expression: user refresh required, not physical
  acceptance. artifacts/results/WEB-038/RESULT.md; unrelated WEB-037 still open.

- [x] **WEB-036 - Help immediately left of Keyboard in phone overlay.** Existing
  Help moved, not cloned;13-control bottom band shifts right without tool-rail/
  D-pad overlap. Eight geometry/Help/focus/desktop-restore, eight Exit and eight
  PWA rows pass; build/package pass. Stock232 manager184029 installed; eight
  served assets/20 protected stock hashes verified. Actual iPhone at18:42:33Z
  loadedweb036.1: Help118/Keyboard162 at y329, all31 controls44px; reviewed
  screenshot. Saved480p/1000 unchanged, X semantics preserved. Compact
  artifacts/results/WEB-036/RESULT.md; no restart/Core/publication or unrelated
  media-matrix claim. Reviewed raws retire recoverably to root deleteme.

- [x] **WEB-034 - Fixed-width upward CEA and stale-caption safeguard.**608
  uses32 columns/fixed RU2..4 rows, preserved empty CR row, consecutive-only
  duplicate controls and no PAC-generated roll-up.708 full windows scroll
  upward with bounded columns. Explicit erase immediate;16s source-time
  inactivity clears/resumes without old memories, pause does not expire.
  23 unit/8 browser rows plus affected CEA/STV/clock/authority/ordinary/TT/DVB
  gates pass. Actual phone/HDMI fixed left rows verified (x248,w355.84 at two
  different texts/video times). Initial user retest still loaded033; explicit
  reload proved034 assets. Natural silent-commercial hardware case is not
  certified; prepared silence injection did not run because discovery failed.
  Final stock232 manager182557/eight served assets/20 protected hashes pass,
  no Core change/restart/publication. artifacts/results/WEB-034/RESULT.md;
  older WEB-022 is not closed by this focused fix.

- [x] **WEB-035 - Long-press X confirms client exit.** Default Cancel/Escape
  returns focus/menu without media changes; green arrow only hides. Confirm
  retires own session/A/V and shows disconnected/Reconnect, never claims to
  terminate iOS app; foreground does not auto-reconnect intentional exit.
  Eight browser rows/56 mobile/8 PWA/8 geometry/26 recovery and input gates
  pass. Actual iPhone confirmation/default Cancel44px/return/media unchanged
  verified18:29:10Z. Confirmed teardown is browser-fixture proof, not a claimed
  physical user Exit. Manager182557 installed; stock files/settings preserved.
  Compact artifacts/results/WEB-035/RESULT.md; broader media/controller scope
  separate, no publication/commit.

- [x] **WEB-033 - Reference phone layout and aligned arrow column.** Preserved
  original ICONS_LAYOUT_MOBILE.png; existing31 controls/listeners rearranged,
  eight-tool left rail and Keyboard/transport/Home/Info/Menu/Back bottom band.
  User refinement shifts D-pad right: actual iPhone852x393 Up/Center/Down and
  Page/Last x749, Left705/Right793,44px targets fully visible. Other positions
  and saved480p/1000kbps unchanged. Eight Chromium/WebKit geometry/safe-area/
  portrait/desktop-restore rows pass; affected56 mobile/8 PWA/4 Settings/15
  input groups, compile/package pass. Stock232 manager165714 installed,
  seven served assets match/20 protected hashes unchanged; no restart/Core
  edits/publication. Compact artifacts/results/WEB-033/RESULT.md. Broader
  trusted-finger/media/controller acceptance stays separate.

- [x] **WEB-030 - Non-editing initial Settings focus.** Initial focus is Back,
  not first native picker. Actual iPhone before/after Player auto/saved profile
  unchanged; final native44px/full-value/Back-parent-focus gate PASS.4 browser
  entry/8 viewport/56 mobile rows pass. Stock232 manager162446 installed with
  seven served assets byte-matched/20 protected hashes unchanged. Compact
  artifacts/results/WEB-030/RESULT.md. No Core change or publication.

- [x] **WEB-031 - Automatic device-resolution video-height limit.** Auto1080
  on actual393x852 DPR3 phone, portable preference resolves existing numeric
  wire values; manual/Source defaults and Copy preserved. Loaded-source Apply
  changes480p852x480 to original1280x720 under1080 cap, no upscale; browser
  remains paused/native gesture boundary, not audible-playback proof. Original
  480/1000kbps restored and verified after final reload.7 Auto/9 P12/19 profile,
  4 entry/13 streaming and affected mobile/PWA gates pass. Compact
  artifacts/results/WEB-031/RESULT.md; no server protocol/Core change.

- [x] **WEB-032 - Phone remote control placement.** Existing31 unique controls
  rearranged, no clones/binding changes. Home/Menu/Back follow forward controls
  in one landscape row; Info/video-info/diagnostics/test/stats left column.
  Portrait wraps navigation intact,44px targets retained; desktop restored on
  breakpoint crossing.6 Chromium/WebKit geometry/input/restore rows and56
  mobile/8 PWA/15 input groups pass. Actual852x393 iPhone screenshot reviewed:
  Info x59 y4, Home/Menu/Back x514/558/602 y329, all44x44. Manager162446;
  compact artifacts/results/WEB-032/RESULT.md. Trusted finger acceptance still
  part of broader WEB-023, not inferred from synthetic operations.

- [x] **WEB-029 - Verify selected bitrate reaches active transcoding.** Actual
  iPhone/stock232 Nightline1000kbps Always transcode, full QSV480p23.976 path.
  Saved/form/requested/effective agree; MIM and ffmpeg.real receive-b:v1000k,
  maxrate1250k, audio192k. Completed video samples0.86..1.114Mbps, aggregate
  output about1.29Mbps including audio/container overhead. Reapply via normal
  input handler replaces exact HLS owner, resumes current position, displays
  Applied and retains settings; replacement packets confirm target. No bitrate
  defect demonstrated and no rate-control runtime change made. Exact numbers/
  boundary in artifacts/results/WEB-029/RESULT.md; compact helper reproduces.

- [x] **WEB-027 - Improve high-DPI SageTV UI text clarity on iPhone HDMI.**
  Browser-only automatic UI raster uses bounded density1..2 and1920x1080
  maximum; explicit fixed resolutions remain exact. Actual installed phone
  output accepted by user: "the STV graphics look so much better". Focused
  DPR3 portrait/landscape Chromium/WebKit, core/orientation/display/recovery
  gates pass. Normal stock232 manager snapshot3.3.0.20261112.155136; all6
  served assets byte-match,20 protected stock files unchanged, no restart.
  See artifacts/results/WEB-027/RESULT.md. No independent iOS HDMI scene claim.

- [x] **WEB-028 - Hide optional Controls launcher by default.** Default hidden,
  optional App preference persisted/profiled; long press retained.4 focused
  DPR3 browser rows,8 PWA and affected mobile/profile gates pass. Actual phone
  verified hidden launcher/preferencefalse and synthetic long-press opens/
  closes production overlay. Synthetic gesture is not trusted finger evidence.
  Same155136 stock manager update; recovery actions independent of launcher.
  See artifacts/results/WEB-028/RESULT.md. No publication.

- [x] **WEB-026 - iPhone orientation leaves partial native SageTV graphics (2026-11-12).**
  Actual852x393 DOM/canvas filled viewport, but native394x794 retained surface
  clipped852x394 drawing and was copied with old bounds. Physical pixel/draw
  trace and Chromium failing regression prove cause. Browser-only correction
  resizes exact old-screen targets, preserves handles, maps exact whole-surface
  stale-bound copies; ordinary textures/previews/partial copies untouched.
  Both engines repeat landscape/portrait/landscape/new/old-copy bounds PASS;
 22 display/16 policy/26 recovery gates PASS. Normal stock232 manager153547,
  source/served/package hashes verified,69 web assets/190 Java8 classes and20
  protected stock files unchanged. Actual phone right-side pixels restored;
  user then rotated portrait/back and confirmed **Now fills the screen**.
  No playback restart, preference/Core edits, public release or Controls-button
  removal. Compact record: artifacts/results/WEB-026/RESULT.md. WEB-023 wider
  playback/physical gesture/controller acceptance stays open.

- [x] **WEB-025 - iPhone foreground recovery and reachable Reconnect (2026-11-12).**
  Actual standalone393x793 phone/HDMI reproduced “Browser GFX queue overflow”
  and mobile CSS hiding Reconnect. Browser-only fix: stage-owned44px recovery
  actions, one bounded foreground health/recreate attempt, healthy session
  retained, pagehide return with/without BFCache, single-flight/generation
  guards. No remote-key/seek/media-start replay or automatic fatal retry loop.
 26 Chromium/WebKit recovery,7 P13 lifecycle,11 P14 diagnostics and8 focused
  iPhone viewport gates PASS;21 host wireless regressions PASS. Java8 package
  verifies69 assets/190 classes and matching embedded WAR. Normal stock232
  manager snapshot3.3.0.20261112.151605 installed, served hashes match source,
 20 protected stock files unchanged, no restart. Actual phone synthetic return
  and visible/hit-tested retry recover to same client identity; bounded one-shot
  failure wrapper restored automatically. User physically closed/reopened app
  and confirmed **Reconnected automatically**. No preference/Core changes,
  active media mutation, commit/publication or all-WEB-023 certification.
  Compact evidence: artifacts/results/WEB-025/RESULT.md.

- [x] **WEB-024 - Connected iPhone usability iteration (2026-11-12).**
  Parent WEB-023/BRIDGE-002. Reproduced physical portrait31-37px targets,
  three category rows and clipped values; corrected44px controls, one-row
  categories, full-width fields/wrapping full selected values and Back/focus.
  Actual iOS ignored select min-height: reversible native-picker probe proved
  explicit height44px fixes it without appearance:none or preference changes.
  Eight focused Chromium/WebKit rows pass again; prior56 mobile/8 PWA/22 display
  and affected input/profile results remain valid. Normal stock232 manager
  snapshot3.3.0.20261112.143931 installed; served HTML/CSS/JS byte-match source,
  all20 protected stock files unchanged. Physical paired-phone393x793 gate
  confirms all five measured targets44px, category strip54px, full value,
  full-width picker, correct Back/icon focus and unchanged media state.
  BRIDGE-005 Guided Access keeps display available; BRIDGE-002 iteration passes.
  No trusted finger/audio/PWA/controller certification: WEB-023 stays open.
  Compact evidence: artifacts/results/WEB-024/RESULT.md. No commit/publication.

- [x] **WEB-018 (2026-11-10), current Vibe input/menu implementation.** Current31
  source-verified icons/Last, scoped compact menus/back/focus, toolbar keys/IME,
  normalized context/hold/repeat/touch mappings and sparse spatial focus.
  Final56 viewport checks in Chromium/WebKit and22 display cases pass;15 input
  groups include gamepad and DVD policy unit cases. Real stock232 GFX/media
  preserved. No physical iPhone/gamepad claim: WEB-023. Compact record:
  artifacts/results/WEB-018/RESULT.md. Raw completed UI captures retired to root
  deleteme after recording results; no publication or Android modification.

- [x] **WEB-019 (2026-11-10), PWA/per-session-transcoding implementation and
  available gates.** Actual MiniClient manifest/Apple metadata/standalone target,
  install help, safe areas, explicit wake lock/Media Session;8 Chromium/WebKit
  offline-shell/no-live-cache cases pass. Stock232 manager installs3.3.0
  development snapshot without Core/FFmpeg changes; full QSV decode/filter/
  encode, live per-client Apply preserving pause, resume and phone-sized Audio/
  calibration(+500ms) pass. Java8/full non-browser validation/reproducible package
  pass. Physical iPhone remains WEB-023; unrelated DVD/long-run rows stay open.
  Compact record: artifacts/results/WEB-019/RESULT.md. Not publicly released.

- [x] **PLUGIN-RENAME-001 (2026-10-21):** Canonical WebClient-Plugin GitHub/
  local identity and PACKAGE_ID; installed IDs/WAR/Jetty/settings unchanged.
  Java8/JDK11 build, deterministic package and complete automated source/
  stream validation pass (optional Chromium gate not requested). Regenerated
  source manifest; existing beta3.2.30 assets remain immutable. Exact-HEAD CI
  is required by the shared publication gate, not a new physical DVD claim.

- 2026-10-09 final pre-commit review: correct the historical changelog's stale
  Unreleased heading to its actual publication date. WEB-017 remains closed in
  ledger, WEB-014/open field work remains unchecked; regenerated source manifest
  and unchanged runtime. Workspace publication/order review unchanged.

- [x] **WEB-017 publication reconciled2026-10-09.** Approved beta3.2.30
  source/artifacts were already published2026-09-29 and Linux/Windows catalog
  entries merged. Independent downloads match GitHub digests and both catalog
  MD5s; platform FFmpeg-plugin dependencies remain correct. No newer runtime
  exists, so no artificial version bump. Original acceptance: publish approved
  beta/source, verify public hashes/CI and submit dependency-correct catalog
  entries while retaining open physical limitations. WEB-014 remains unchecked.
  Pre-commit ledger/source-manifest review completed; workspace publication
  priority reviewed, no new full matrix or server changes.

- 2026-10-08 pre-commit source-sync review: workflow policy and manifest only;
  browser/player runtime is unchanged. Regenerate/check the tracked manifest;
  source synchronization does not close WEB-014 or publish plugin artifacts.
  Completed checkoffs remain here; workspace order reviewed305.

| Revision | Date | Change |
|---|---|---|
| 9 | 2026-09-30 | Applied the workspace pre-commit task-maintenance rule: active sections now contain unchecked work only, while all 93 completed checkoffs retain their IDs, evidence, phase context, and parent context under this checklist change ledger. |
| 8 | 2026-09-25 | Implemented P06 ordinary subtitles: exact-associated embedded/sidecar discovery, sanitized text cues, PGS/DVD bitmap adaptation to LOCAL_FILE RGBA, independent schema-6 controls and shared lifecycle. WP06-004 genuine external IDX/SUB field acceptance remains open. |
| 7 | 2026-09-25 | Implemented P05 caption authority: persisted OFF/CC1/CC2/STV/DVB model, evidence-aware virtual slot resolution, event-225 A/53 bridge, Teletext-to-CEA608 STV bridge, single-renderer ownership and VIDEO_CC_STATE fallback behavior. Stock-server field rows remain open. |
| 6 | 2026-09-25 | Implemented P04 DVB bitmap per-session decoder, original-source pump, exact 2/4/8-bit RGBA/alpha vectors, browser bitmap canvas, explicit physical service selection and ordinary-video media36/type1 PID control. WP04-007 remains real-source field acceptance pending; P05 is next. |
| 5 | 2026-09-24 | Implemented P03 Teletext per-session decoder, original-source pump, service/page selection, browser-clock presentation, diagnostics and generated/Chromium tests. WP03-008 remains real-source field acceptance pending; P04 not started. |
| 4 | 2026-09-24 | Completed P02: per-session source/seek/FLUSH epochs, typed PID/service inventory, versioned text/bitmap cue contract, bounded original-source subtitle branch, decoder-placement ADR, PTS/presentation clock mapping, schema-2 profile migration, and explicit capability/resource limits. Added local executable coverage; no Teletext/DVB/PGS/VobSub decoder UI is enabled. |
| 3 | 2026-09-24 | Completed the P01 local exit gate: reconciled 1,066 frozen changelog bullets with zero unclassified, inventoried 102 relevant upstream test files, identified the live stock server/version/STV from supplied logs, retained the untouched 235-case baseline and fixture registry, and left real pinned vendor MSE playback explicitly external-pending. No runtime implementation or P02+ code change. |
| 1 | 2026-09-24 | Created P00–P17 and permanent WP task IDs; pinned the exact input/upstream; added source-gap, decision and test matrices; verified documentation-only packaging. No runtime implementation started. |

| 2 | 2026-09-24 | P01: completed current-policy reconciliation, untouched baseline rerun, fixture registry, preservation gates and delta tooling. Retained WP01-001 PARTIAL and WP01-004/006 BLOCKED. Added248 normalized UP records/68 upstream-task mappings, fresh 235-case baseline and synthetic decoder evidence; production source/WAR unchanged. |


### Archived completed checklist items (2026-09-30)

These completed items were moved from active task sections immediately
before commit. Stable IDs, acceptance evidence, and source context are
preserved; active sections contain unchecked work only.

#### From `# OpenSageTV Vibe Web Client Plugin — active task list`

- [x] WEB-001 Safely inspect and import the supplied 3.2.29 P14 archive.

- [x] WEB-002 Preserve and inventory all historical Markdown/parity evidence.

- [x] WEB-003 Create the active `opensagetv-vibe-web-client-plugin` project.

- [x] WEB-004 Add common Vibe workflow, governance, licensing, and release files.

- [x] WEB-005 Require the Linux Vibe FFmpeg Plugin in the local installer.

- [x] WEB-006 Resolve production transcoding through `SageTVTranscoder` instead
  of directly selecting SageTV's stock `ffmpeg`.

- [x] WEB-007 Add deterministic Linux and Windows plugin manifests/packages.

- [x] WEB-008 Add Web Client commands/mounts to the unified build environment.

- [x] WEB-009 Run the full local generated, Java, JavaScript, package, and
  offline-browser validation suites.

- [x] WEB-010 Commission the development package on Vibe server `.232` without
  modifying stock `Sage.jar` or stock `ffmpeg`.

- [x] WEB-011 Verify required FFmpeg Plugin discovery/runtime status on `.232`.

- [x] WEB-012 Verify HTML5 HLS transcoding of ATSC MPEG-2 media on `.232`.

- [x] WEB-013 Verify applicable H.264/H.265, audio, seek, growing/live,
  CEA/Teletext/DVB/file-subtitle, diagnostics, and recovery gates on `.232`.
  H.264/audio/seek/CEA/Teletext/DVB/diagnostics/recovery passed. No indexed
  H.265 or ordinary-file-subtitle fixture and no active growing recording were
  available on `.232`; their generated/local gates passed and the missing
  physical rows remain explicitly unclaimed in `docs/VALIDATION-3.2.30.md`.

- [x] WEB-015 Record exact generated versus physical evidence in the durable
  project documents and regenerate the source manifest.

- [x] WEB-016 Prepare local release artifacts but do not publish until the user
  gives final approval.


#### From `# v3.2.29 field fix — DVD menu retained frame`

- [x] Cache real decoded DVD frames before one-picture menu cells disappear.

- [x] Promote cached frame at native FLUSH/freeze with generation matching.

- [x] Retain previous menu background through SPU-only/no-video cells; never paint black on cache miss.

- [x] Release retained still only after replacement generation decodes a real frame.

- [x] Add browser regression for post-FLUSH late events and no-video generation behavior.

- [x] Field verify authored DVD menu background + SPU highlight/button navigation on the authored Vibe fixture, including return-to-root and a second submenu entry.


#### From `## P00 — Preserve the working build and publish the plan`

- [x] **WP00-001 — Freeze baseline identity.** Record the input ZIP, original manifest, packaged WAR, installer and runtime-file hashes. Keep the existing root folder and runnable version.
  **Acceptance:** All original manifest entries verify; the standalone and packaged WARs and the installer WAR are identical.
  **Evidence:** `docs/parity/PLANNING_VERIFICATION.json` and the planning documents; no playback claim.

- [x] **WP00-002 — Pin the requested upstream.** Use the requested Vibe repository source/dev tree and record its current commit, actual Git tree and task revision. Do not substitute source/existing or the older OpenSageTV client.
  **Acceptance:** Reference lock identifies commit f1ba340e05fe18eaaba939253a933c3dfe6d6caf and tree 06a4c99958b8e07f6ad84b0c0d721a7b92e71918; task revision 71 and v0.5.95 checkpoint are recorded.
  **Evidence:** `docs/parity/PLANNING_VERIFICATION.json` and the planning documents; no playback claim.

- [x] **WP00-003 — Record confirmed gaps.** Inspect the local media bridge, settings, caption extraction, capability replies and project limitations against the reviewed Vibe sources.
  **Acceptance:** The matrix distinguishes missing code, partial implementation, retained behavior, platform adaptation and upstream-open work.
  **Evidence:** `docs/parity/PLANNING_VERIFICATION.json` and the planning documents; no playback claim.

- [x] **WP00-004 — Publish all phases.** Create permanent task IDs, dependencies, implementation boundaries and acceptance criteria, plus a test/fixture matrix.
  **Acceptance:** Every phase has explicit inputs, outputs, tasks and an exit gate; no implementation checkbox is marked complete.
  **Evidence:** `docs/parity/PLANNING_VERIFICATION.json` and the planning documents; no playback claim.

- [x] **WP00-005 — Update project navigation.** Link the plan from README, handoff, architecture and changelog while preserving all inherited contents and historical validation.
  **Acceptance:** The next developer can find the authoritative task list without relying on this chat.
  **Evidence:** `docs/parity/PLANNING_VERIFICATION.json` and the planning documents; no playback claim.

- [x] **WP00-006 — Verify the planning archive.** Regenerate the full-project manifest and compare every original entry, runtime resource, build script, test, WAR and installer to the input archive.
  **Acceptance:** Only declared planning documentation and the manifest change; all original files remain present; package-level checks pass.
  **Evidence:** `docs/parity/PLANNING_VERIFICATION.json` and the planning documents; no playback claim.

**Phase exit gate:** Planning documentation and archive integrity only. This phase is not a playback, subtitle, DVD, hardware or regression-test pass.


#### From `## P01 — Complete the upstream fix ledger and regression baseline`

- [x] **WP01-001 — Exhaustive change intake.** Enumerate the pinned source/dev feature families, completed upstream task IDs, all changelog fix entries and relevant regression tests. Create a per-fix ledger with upstream evidence, browser disposition and a WP task. The supplied matrix is a reviewed starting inventory, not a claim that every historical commit has been audited.
  **Acceptance:** Zero unclassified in-scope fix entries at the pinned checkpoint. Any exclusion, duplicate or superseded behavior has a written reason; unseen/local Android changes are not invented.
  **Status r3:** DONE — all 1,066 frozen top-level changelog entries were scope-reconciled with zero unclassified; the 248 normalized functional ledger supplies per-fix browser disposition/WP targets, and 102 relevant regression-source files were inventoried from 162 total test files.
  **Evidence:** `docs/parity/p01/LITERAL_CHANGELOG_RECONCILIATION.json`, `docs/parity/UPSTREAM_FIX_LEDGER.json`, `docs/parity/p01/UPSTREAM_RELEVANT_TESTS.json`.

- [x] **WP01-002 — Resolve history and open items.** Use current TASKS and runtime behavior when old changelog entries conflict. Preserve open upstream DVD-001, SEEK-001 and audio/device acceptance items separately from completed subfixes.
  **Acceptance:** DVB is not reintroduced inside CC1/CC2 from an older note; upstream-open gates are not converted into browser passes.
  **Status r2:** DONE. Acceptance met at the stated audit/test boundary; no new playback feature is claimed.
  **Evidence:** `docs/parity/p01/SUPERSESSION_DECISIONS.md`, `docs/parity/p01/UPSTREAM_TASK_CROSSWALK.json`.

- [x] **WP01-003 — Rerun untouched baseline.** Run the existing Java, Node, browser, FFmpeg and packaging suites against the exact original 3.2.4 source and retain unedited transcripts.
  **Acceptance:** Baseline failures or unavailable dependencies are recorded before patching. Inherited 235-scenario claims are not relabeled as new executions.
  **Status r2:** DONE. Acceptance met at the stated audit/test boundary; no new playback feature is claimed.
  **Evidence:** `docs/parity/p01/evidence/baseline-result.json`, `docs/parity/p01/evidence/baseline-validation.log`.

- [x] **WP01-005 — Register fixtures and expectations.** Create a durable fixture registry for broadcast captions, DVD menus/stills, multiple audio/subtitle streams, VBR seeks, discontinuities, short and long media. Capture hashes, expected tracks/languages/PIDs/pages and safe sharing rules.
  **Acceptance:** Each fixture identifies its origin, expected outputs and allowed test operations. Missing private recordings are marked unavailable rather than replaced with a fake pass.
  **Status r2:** DONE. Acceptance met at the stated audit/test boundary; no new playback feature is claimed.
  **Evidence:** `docs/parity/p01/FIXTURE_REGISTRY.json`, `docs/parity/p01/evidence/fixture-reference-result.json`.

- [x] **WP01-006 — Stock and extended server separation.** Record exact Sage.jar identity and STV for the stock gate. Keep a separately labeled extended-Core test profile only when available and approved.
  **Acceptance:** No test against a Vibe/custom Core is accepted as proof of stock compatibility; test controls use documented public APIs.
  **Status r3:** DONE — the supplied live server log identifies SageTV 9.2.10.1054, `Sage.jar` on the server classpath and active `/opt/sagetv/server/STVs/SageTV7/SageTV7.xml`; extended Core remains separately unapproved. Deployed-file SHA-256 values are unavailable and explicitly not invented.
  **Evidence:** `docs/parity/p01/SERVER_IDENTITY.json`, `docs/parity/p01/SERVER_PROFILES.json`.

- [x] **WP01-007 — Regression preservation checklist.** Carry first-FLIPBUFFER gating, crypto ACK ordering, type-5 recovery, the actual Vibe overlay, 3.2.4 video placement, minimal startup and reserve filling into mandatory regression gates.
  **Acceptance:** Each inherited behavior has a test identifier and a rollback baseline.
  **Status r2:** DONE. Acceptance met at the stated audit/test boundary; no new playback feature is claimed.
  **Evidence:** `docs/parity/p01/REGRESSION_PRESERVATION.md`, `docs/parity/p01/BASELINE_TEST_INVENTORY.json`.

- [x] **WP01-008 — Source delta rule.** Before implementation or release, compare the then-current upstream to the frozen pin and add newly discovered fixes under new IDs; do not silently move the baseline.
  **Acceptance:** Every pin update has an explicit delta/revision ledger and unchanged completed task history.
  **Status r2:** DONE. Acceptance met at the stated audit/test boundary; no new playback feature is claimed.
  **Evidence:** `docs/parity/p01/SOURCE_DELTA.md`, `docs/parity/p01/evidence/upstream-head.json`.

**Phase exit gate:** Reviewed fix ledger, reproducible baseline and fixture registry exist; genuine failures and unavailable live tests remain explicit.


#### From `## P02 — Shared playback, track and subtitle architecture`

- [x] **WP02-001 — Session and epoch ownership.** Specify one playback-session identity with separate seek/FLUSH/source generations, selected tracks, clock mapping and cancellation ownership. Every callback and request must reject an obsolete session.
  **Acceptance:** Two simultaneous browser clients, a replacement recording and a stale response cannot alter one another’s video or captions.
  **Status r4:** DONE — local architecture/contract acceptance met; decoder-specific visible playback remains P03/P04/P06.
  **Evidence:** `docs/parity/p02/ARCHITECTURE.md`, `docs/parity/p02/VALIDATION.md`.

- [x] **WP02-002 — Typed service inventory.** Extend probing beyond audio ordinal/index to preserve source PID, codec, language, service/page IDs, composition/ancillary page IDs, accessibility, forced/default flags and evidence quality. Use bounded in-stream discovery when ffprobe metadata is insufficient.
  **Acceptance:** Inventory distinguishes observed services, metadata-only candidates and unavailable tracks; CEA-608 language remains Unknown.
  **Status r4:** DONE — local architecture/contract acceptance met; decoder-specific visible playback remains P03/P04/P06.
  **Evidence:** `docs/parity/p02/ARCHITECTURE.md`, `docs/parity/p02/VALIDATION.md`.

- [x] **WP02-003 — Shared cue contract.** Define versioned text and straight-alpha bitmap cues with session/epoch, presentation timestamp, clear/end semantics, canvas dimensions, placement and bounded payload size.
  **Acceptance:** Text and bitmap cues can share scheduling but never share an incorrect decoder or render-owner identity.
  **Status r4:** DONE — local architecture/contract acceptance met; decoder-specific visible playback remains P03/P04/P06.
  **Evidence:** `docs/parity/p02/ARCHITECTURE.md`, `docs/parity/p02/VALIDATION.md`.

- [x] **WP02-004 — Source-preserving subtitle branch.** Tap/remux selected original subtitle streams before the current -sn/-dn removal and before video encoding. Design a bounded subtitle side channel for both MPEG-TS and HLS delivery without sending source video twice to the browser.
  **Acceptance:** A hardware-encoded video does not need to preserve subtitle packets to retain captions; subtitle failure does not silently stop A/V.
  **Status r4:** DONE — local architecture/contract acceptance met; decoder-specific visible playback remains P03/P04/P06.
  **Evidence:** `docs/parity/p02/ARCHITECTURE.md`, `docs/parity/p02/VALIDATION.md`.

- [x] **WP02-005 — Decoder placement decision.** Approve the architecture for Vibe’s platform-neutral Java Teletext/DVD core and a browser-compatible DVB/PGS decoder adapter. Compare a vetted Java implementation with a capability-probed libavcodec helper. Keep dependencies isolated and licensed; Android Bitmap/Media3 classes are not JVM drop-ins.
  **Acceptance:** ADR records actual decoder APIs, build/deployment dependencies, license obligations, data limits, cancellation and fallback. No unimplemented decoder is advertised.
  **Status r4:** DONE — local architecture/contract acceptance met; decoder-specific visible playback remains P03/P04/P06.
  **Evidence:** `docs/parity/p02/ARCHITECTURE.md`, `docs/parity/p02/ADR_DECODER_PLACEMENT.md`, `docs/parity/p02/VALIDATION.md`.

- [x] **WP02-006 — Clock mapping and bounded queues.** Map source PTS, FFmpeg output timestamps, browser currentTime, caption delay and recording-relative time explicitly. Define wrap/discontinuity handling, queue bounds and backpressure rather than arbitrary sleeps.
  **Acceptance:** Pause freezes presentation, time seeks clear old cues, captions keep advancing when native OSD is hidden, and read-ahead cannot render future cues early.
  **Status r4:** DONE — local architecture/contract acceptance met; decoder-specific visible playback remains P03/P04/P06.
  **Evidence:** `docs/parity/p02/ARCHITECTURE.md`, `docs/parity/p02/VALIDATION.md`.

- [x] **WP02-007 — Configuration migration.** Version the profile schema. Preserve bitrate/audio/display/client settings; keep current literal 608 CC1–CC4/708 service selections as explicit compatible choices instead of silently changing their meaning into virtual slots.
  **Acceptance:** Old 3.2.4 profiles load without resets, explicit Off survives, per-recording indices do not leak into other recordings, and effective values remain visible.
  **Status r4:** DONE — local architecture/contract acceptance met; decoder-specific visible playback remains P03/P04/P06.
  **Evidence:** `docs/parity/p02/ARCHITECTURE.md`, `docs/parity/p02/VALIDATION.md`.

- [x] **WP02-008 — Capability truth and resource limits.** Define actual support per source, decoder, transport and renderer, including maximum bitmap dimensions, total decoded bytes, active taps, readers and CPU time.
  **Acceptance:** Malformed subtitle data, unsupported codecs and exhausted quotas produce bounded errors with normal video remaining usable.
  **Status r4:** DONE — local architecture/contract acceptance met; decoder-specific visible playback remains P03/P04/P06.
  **Evidence:** `docs/parity/p02/ARCHITECTURE.md`, `docs/parity/p02/VALIDATION.md`.

**Phase exit gate:** Versioned contracts, session isolation, bounded resources, configuration migration and source-preservation tests pass before decoder UI switches are enabled.


#### From `## P03 — DVB Teletext subtitle decoding and continuous presentation`

- [x] **WP03-001 — Port with per-session ownership.** Adapt TeletextSubtitleEngine into one instance per playback instead of copying its Android process-global active Session/LOCK. Retain provenance and isolate parser state from other browsers.
  **Acceptance:** Two different page-888 recordings render independently; stopping either leaves the other unchanged.
  **Status r5:** DONE at the local/generated acceptance boundary. Real-source claims are confined to WP03-008.
  **Evidence:** `docs/parity/p03/REPORT.md`, `docs/parity/p03/VALIDATION.md`.

- [x] **WP03-002 — Discover actual services.** Parse PAT/PMT and stream type 0x06/descriptor 0x56, accepting subtitle service types 2 and 5 with language, magazine and page. Bound tables and account for program changes.
  **Acceptance:** Breakfast/Classic Holby-style positive fixtures discover expected pages; a Taskmaster-style DVB-only fixture reports no Teletext.
  **Status r5:** DONE at the local/generated acceptance boundary. Real-source claims are confined to WP03-008.
  **Evidence:** `docs/parity/p03/REPORT.md`, `docs/parity/p03/VALIDATION.md`.

- [x] **WP03-003 — Reassemble transport and PES.** Retain fragment-safe TS/PES/data-unit framing, PTS and expected byte positions; handle supported TS packet sizes, continuity loss, duplicate packets, seek and source replacement.
  **Acceptance:** Split packets, partial headers, discontinuity and malformed lengths are exercised without stale page emission or unbounded memory.
  **Status r5:** DONE at the local/generated acceptance boundary. Real-source claims are confined to WP03-008.
  **Evidence:** `docs/parity/p03/REPORT.md`, `docs/parity/p03/VALIDATION.md`.

- [x] **WP03-004 — Match the proven decoder subset.** Port Hamming address/page/row decoding, erase-page handling and broadcast Latin G0/control behavior demonstrated by Vibe. Character-set, color or graphics features beyond that subset require separately identified enhancement tasks.
  **Acceptance:** Known packet vectors produce expected text and clear events. Documentation does not claim a complete interactive Teletext browser or all national sets.
  **Status r5:** DONE at the local/generated acceptance boundary. Real-source claims are confined to WP03-008.
  **Evidence:** `docs/parity/p03/REPORT.md`, `docs/parity/p03/VALIDATION.md`.

- [x] **WP03-005 — Independent presentation clock.** Deliver ordered cues from an independent lifecycle-bound clock while the native timeline is hidden. Serialize simultaneous clock drains and apply playback pause/delay correctly.
  **Acceptance:** A sustained OSD-hidden test continues to show changing cues; pause/resume and delayed-caption tests prove synchronization rather than packet counts alone.
  **Status r5:** DONE at the local/generated acceptance boundary. Real-source claims are confined to WP03-008.
  **Evidence:** `docs/parity/p03/REPORT.md`, `docs/parity/p03/VALIDATION.md`.

- [x] **WP03-006 — Track selection and restart safety.** Expose discovered Teletext pages through virtual CC profiles and an explicit service selector; re-resolve after late discovery. Clear pending text on seek/FLUSH/source replacement and honor Off.
  **Acceptance:** Rapid Off/CC1/CC2/Off, same-page reselection, late PMT discovery and seek-away/back show no frozen or duplicate caption.
  **Status r5:** DONE at the local/generated acceptance boundary. Real-source claims are confined to WP03-008.
  **Evidence:** `docs/parity/p03/REPORT.md`, `docs/parity/p03/VALIDATION.md`.

- [x] **WP03-007 — Preservation diagnostics.** Port a dormant, bounded Teletext preservation probe distinguishing no descriptor, descriptor-only, PES-only, data units and decoded presentation. Do not export decoded text or media payload.
  **Acceptance:** Diagnostics separately prove transport preservation and rendering, include cancellation, and remain inactive outside an explicit test.
  **Status r5:** DONE at the local/generated acceptance boundary. Real-source claims are confined to WP03-008.
  **Evidence:** `docs/parity/p03/REPORT.md`, `docs/parity/p03/VALIDATION.md`.


#### From `## P04 — DVB bitmap subtitles`

- [x] **WP04-001 — Discover DVB identity.** Keep the source PID and descriptor 0x59 service metadata, composition/ancillary page identities, language and hearing-impaired designation distinct from ffprobe array positions.
  **Acceptance:** Multiple services sharing a transport cannot be accidentally selected by a UI ordinal or CEA service number.
  **Status r6:** DONE at the local/generated acceptance boundary. Real-source visible/timing acceptance remains WP04-007.
  **Evidence:** `docs/parity/p04/REPORT.md`, `docs/parity/p04/VALIDATION.md`.

- [x] **WP04-002 — Decode complete display sets.** Implement the selected backend for page/region/object/CLUT/display-definition state, 2/4/8-bit pixels, transparency, version changes and partial PES. Preserve clear/end/timeout semantics.
  **Acceptance:** Known vectors verify exact pixels and alpha, display placement and clears; malformed dimensions/lengths are safely rejected.
  **Status r6:** DONE at the local/generated acceptance boundary. Real-source visible/timing acceptance remains WP04-007.
  **Evidence:** `docs/parity/p04/REPORT.md`, `docs/parity/p04/VALIDATION.md`.

- [x] **WP04-003 — Render on a separate bitmap surface.** Send timed bitmap cues or decoded rectangles through the shared contract; render above video with the same source-to-display transform, below browser controls as appropriate.
  **Acceptance:** PAL/HD, previews, Fill/Fit/Stretch, fullscreen and OSD transitions maintain subtitle geometry without changing video bounds.
  **Status r6:** DONE at the local/generated acceptance boundary. Real-source visible/timing acceptance remains WP04-007.
  **Evidence:** `docs/parity/p04/REPORT.md`, `docs/parity/p04/VALIDATION.md`.

- [x] **WP04-004 — Explicit DVB mode.** Add the single top-level DVB choice and a discovered-track selector. Keep DVB out of CC1/CC2 Auto/type mappings, matching the current Android policy.
  **Acceptance:** Selecting DVB persists after reopening settings and after asynchronous discovery; no Teletext renderer or event-225 text conversion is activated.
  **Status r6:** DONE at the local/generated acceptance boundary. Real-source visible/timing acceptance remains WP04-007.
  **Evidence:** `docs/parity/p04/REPORT.md`, `docs/parity/p04/VALIDATION.md`.

- [x] **WP04-005 — PID and disable control.** Provide the ordinary-video media-command-36/type-1 adapter and disabled-track handling without confusing it with DVD private-stream selection.
  **Acceptance:** PID selection, unknown PID, disable sentinel and late track discovery are tested independently of native DVD sessions.
  **Status r6:** DONE at the local/generated acceptance boundary. Real-source visible/timing acceptance remains WP04-007.
  **Evidence:** `docs/parity/p04/REPORT.md`, `docs/parity/p04/VALIDATION.md`.

- [x] **WP04-006 — Preserve through transcoding.** Keep bitmap subtitles outside the video encoder unless an explicit, separately tested burn-in mode is chosen. Capability-check any FFmpeg/library dependency.
  **Acceptance:** Hardware and software video encoding retain the same selected subtitle pixels; subtitle clearing does not wait for a new video segment.
  **Status r6:** DONE at the local/generated acceptance boundary. Real-source visible/timing acceptance remains WP04-007.
  **Evidence:** `docs/parity/p04/REPORT.md`, `docs/parity/p04/VALIDATION.md`.


#### From `## P05 — Stock SageTV CC authority and virtual CC1/CC2`

- [x] **WP05-001 — Current caption-mode model.** Implement OFF, CC1, CC2, STV and DVB with two virtual CC profiles using Auto/Teletext/CEA-608/CEA-708 and discovered language/service choices. Keep literal legacy CEA choices addressable.
  **Acceptance:** DVB never resolves through a virtual CC slot; ordinary SRT/PGS/DVD language preference never enables broadcast CC.
  **Status r7:** COMPLETE_LOCAL. Implemented and covered by generated/vector/browser policy tests; no stock-server claim is required for this row.
  **Evidence:** `docs/parity/p05/REPORT.md`, `docs/parity/p05/VALIDATION.md`, `docs/parity/p05/FIELD_ACCEPTANCE.md`.

- [x] **WP05-002 — Evidence-based Auto resolution.** Use English-first, distinct-service preference where appropriate; distinguish real observed CEA from synthetic extractor placeholders. Do not invent CEA-608 language metadata.
  **Acceptance:** UK Teletext is not displaced by an empty synthetic CEA entry; two described services can resolve independently.
  **Status r7:** COMPLETE_LOCAL. Implemented and covered by generated/vector/browser policy tests; no stock-server claim is required for this row.
  **Evidence:** `docs/parity/p05/REPORT.md`, `docs/parity/p05/VALIDATION.md`, `docs/parity/p05/FIELD_ACCEPTANCE.md`.

- [x] **WP05-004 — Single caption renderer.** Explicit local modes must reset/drain the legacy caption path before local presentation. STV mode must stop the local owner and respect actual server state when available.
  **Acceptance:** Switching STV -> CC1 -> DVB -> Off leaves only the intended caption renderer and no previously painted ghost text.
  **Status r7:** COMPLETE_LOCAL. Implemented and covered by generated/vector/browser policy tests; no stock-server claim is required for this row.
  **Evidence:** `docs/parity/p05/REPORT.md`, `docs/parity/p05/VALIDATION.md`, `docs/parity/p05/FIELD_ACCEPTANCE.md`.

- [x] **WP05-007 — UI and persistence.** Use the existing Vibe overlay caption icon to open compact nested settings with live inventory and effective-source labels. Preserve parent focus and explicit selection after track refresh.
  **Acceptance:** Keyboard/touch/remote navigation reaches every control; reopening the menu never silently changes DVB to STV or an unavailable service.
  **Status r7:** COMPLETE_LOCAL. Implemented and covered by generated/vector/browser policy tests; no stock-server claim is required for this row.
  **Evidence:** `docs/parity/p05/REPORT.md`, `docs/parity/p05/VALIDATION.md`, `docs/parity/p05/FIELD_ACCEPTANCE.md`.

**Phase exit gate:** Stock STV authority, virtual text-caption slots and explicit local DVB have mutually consistent, nonduplicating behavior with separate ordinary subtitles.


#### From `## P06 — Ordinary text, PGS and VobSub/file subtitles`

- [x] **WP06-001 — Embedded and sidecar discovery.** Discover supported embedded text/PGS/VobSub tracks and explicitly associated sidecar files using the active authorized MediaFile. Preserve language/title/default/forced metadata.
  **Acceptance:** Track identities survive refresh and unrelated same-basename files or paths cannot be read through a subtitle request.
  **Status r8:** PASS_LOCAL. Exact-basename embedded/sidecar discovery and unrelated-path rejection pass; metadata and IDX language/substream mapping are retained without exposing browser-selected paths.
  **Evidence:** `docs/parity/p06/REPORT.md`, `docs/parity/p06/VALIDATION.md`, `docs/parity/p06/FIELD_ACCEPTANCE.md`.

- [x] **WP06-002 — Text conversion and rendering.** Provide SRT/WebVTT and only the additional text formats confirmed by the ledger through safe browser cues; document any ASS/SSA style loss or unsupported variants. Never insert subtitle text as executable HTML.
  **Acceptance:** Unicode, overlapping cues, clear/end behavior, basic positioning and hostile markup tests pass.
  **Status r8:** PASS_LOCAL. Unicode, overlap, hostile-markup, basic WebVTT positioning, correct expiration and production-DOM textContent rendering pass.
  **Evidence:** `docs/parity/p06/REPORT.md`, `docs/parity/p06/VALIDATION.md`, `docs/parity/p06/FIELD_ACCEPTANCE.md`.

- [x] **WP06-003 — PGS bitmap adapter.** Implement composition/palette/object/clear handling with correct canvas and forced flags through the selected vetted backend. Treat PGS subtitles in files separately from Blu-ray navigation.
  **Acceptance:** A PGS-bearing MKV renders and clears correctly; this does not count as BDMV/BD-J playback support.
  **Status r8:** PASS_LOCAL. Sidecar SUP and generated PGS-bearing MKV decode through FFmpeg bitmap adaptation to LOCAL_FILE straight-alpha RGBA and clear correctly; no Blu-ray navigation claim is made.
  **Evidence:** `docs/parity/p06/REPORT.md`, `docs/parity/p06/VALIDATION.md`, `docs/parity/p06/FIELD_ACCEPTANCE.md`.

- [x] **WP06-005 — Independent selection and scope.** Add ordinary subtitle Off/Auto/track, language, delay and forced-only policy separate from CC. Define when intentionally enabling file subtitles and broadcast captions may coexist.
  **Acceptance:** Changing CC does not alter ordinary subtitles; Off remains authoritative; session-only and saved defaults are distinguished.
  **Status r8:** PASS_LOCAL. Schema-6 Off/Auto/Selected-track, language, delay and forced-only policy is independent of CC; selected track is session-only and production DOM proves intentional coexistence on separate surfaces.
  **Evidence:** `docs/parity/p06/REPORT.md`, `docs/parity/p06/VALIDATION.md`, `docs/parity/p06/FIELD_ACCEPTANCE.md`.

- [x] **WP06-006 — Seek and lifecycle coverage.** Use the shared epoch clock, bounds and cancellation; validate video copy/transcode, pause, subtitle offsets, seek, file end and rapid switching.
  **Acceptance:** No stale text/bitmap or orphan extraction process after stop/reconnect; unsupported formats never appear as working choices.
  **Status r8:** PASS_LOCAL. Shared epoch invalidates both queues on seek/flush/source replacement, workers stop on teardown, offsets/end/overlap are covered, and long HLS/real FFmpeg regressions remain clean. Pipe/concat ordinary extraction fails explicitly unsupported rather than appearing functional.
  **Evidence:** `docs/parity/p06/REPORT.md`, `docs/parity/p06/VALIDATION.md`, `docs/parity/p06/FIELD_ACCEPTANCE.md`.

**Phase exit gate:** Supported ordinary subtitle types have real decoding/rendering and independent controls; remaining format limitations are explicit.


#### From `## P07 — Native DVD protocol and pushed-media session`

- [x] **WP07-002 — INIT without OPENURL.** Add a lazily initialized DVD session with correct prebuffer capacity; distinguish real MPEG-PS/metadata/drain polls from startup bandwidth probes.
  **Acceptance:** INIT -> GETMEDIATIME -> empty poll -> DVD metadata -> PUSHBUFFER works without OPENURL, while four synthetic 16 KiB probes never start a DVD player.
  **Status r9:** PASS_LOCAL. Lazy pending sessions return native capacity/media time before OPENURL, ignore non-PS 16 KiB bandwidth probes, and activate only from DVD metadata, drain semantics or MPEG-PS pack data.
  **Evidence:** `docs/parity/p07/REPORT.md`, `docs/parity/p07/VALIDATION.md`.

- [x] **WP07-003 — Mandatory reply contracts.** Implement commands 32–37 with bounds-checked payloads and the required four-byte replies on success, missing-player and error paths. Keep SEEK reply length and ordinary media behavior unchanged.
  **Acceptance:** A real-socket peer verifies exact reply lengths with malformed data and interleaved control; no media-socket desynchronization or 30-second stall.
  **Status r9:** PASS_LOCAL. Real loopback MiniClient type-1/type-0 sockets verify commands 32–37, malformed NEWCELL error, interleaved GETMEDIATIME, and zero-byte SEEK without shifting subsequent replies.
  **Evidence:** `docs/parity/p07/REPORT.md`, `docs/parity/p07/VALIDATION.md`.

- [x] **WP07-004 — Real pushed-byte ownership.** Introduce a bounded DVD MPEG-PS input queue/spool and producer-consumer backpressure. Stop treating accepted media bytes as a capacity-only probe.
  **Acceptance:** Every accepted byte is accounted for exactly once; full buffers apply truthful backpressure and memory/disk use stay bounded.
  **Status r9:** PASS_LOCAL. The 4 MiB generation-aware ring accepts whole PUSH payloads or fails without partial writes, blocks only to a bounded deadline, and records exact lifetime/epoch accepted/read counts.
  **Evidence:** `docs/parity/p07/REPORT.md`, `docs/parity/p07/VALIDATION.md`.

- [x] **WP07-005 — Transient segment EOS and drain.** Implement 0x80 segment end and 0x100 drain polling with -2 only at the appropriate decoder/input boundary. Never declare a title complete simply because a DVD menu/cell ended.
  **Acceptance:** Short menu cells advance, long buffered titles are not discarded, and drain state cannot deadlock against the producer.
  **Status r9:** PASS_LOCAL. `0x80` marks only the current reusable segment generation; the generated consumer must consume input, observe segment EOF and mark the same decoder generation drained before a normal post-data `0x100` returns `-2`.
  **Evidence:** `docs/parity/p07/REPORT.md`, `docs/parity/p07/VALIDATION.md`.

- [x] **WP07-006 — FLUSH epochs and cancellation.** Ignore the harmless pre-data DVD initialization flush; post-data FLUSH creates a new byte/decoder generation while retaining required playback intent. Scope drain one-shot state to generation, not byte count.
  **Acceptance:** Two equal-sized consecutive menu cells work; stale reader callbacks and Stop/DEINIT cannot revive a retired DVD generation.
  **Status r9:** PASS_LOCAL. Pre-data FLUSH is a no-op; post-data FLUSH increments generation, cancels blocked old readers, resets epoch accounting and accepts an equal-sized replacement cell as new input.
  **Evidence:** `docs/parity/p07/REPORT.md`, `docs/parity/p07/VALIDATION.md`.

- [x] **WP07-007 — Clock and format commands.** Define STC/NEWCELL interpretation and explicit DVD clock conversion before accepting them. Preserve DVD four-byte GETMEDIATIME/PUSHBUFFER responses independently of optional ordinary-Push telemetry.
  **Acceptance:** Native time and all later command replies remain aligned across cell, seek and format changes.
  **Status r9:** PASS_LOCAL. NEWCELL signed offsets and unsigned STC wire values are converted from 45 kHz to 90 kHz with 33-bit wrap handling; a 45,000 STC reports 1,000 ms and socket replies remain four-byte aligned.
  **Evidence:** `docs/parity/p07/REPORT.md`, `docs/parity/p07/VALIDATION.md`.

- [x] **WP07-008 — Failure isolation.** Keep protocol readers responsive; run blocking FFmpeg startup/cleanup outside native reply locks with bounded deadlines and visible errors.
  **Acceptance:** Encoder startup failure leaves a valid GFX connection and a truthful failed playback state, not a forged successful DVD capability.
  **Status r9:** PASS_LOCAL_AT_P07_BOUNDARY. P07 does not start FFmpeg/decoder work in the native media reply path. Input backpressure has a bounded timeout and a failed write never partially accepts data; inherited GFX startup, recovery and authentication regressions remain clean. P08 owns the actual converter-startup failure gate when it attaches the MPEG-PS consumer.
  **Evidence:** `docs/parity/p07/REPORT.md`, `docs/parity/p07/VALIDATION.md`.

**Phase exit gate:** The local native DVD wire/input session accepts real bytes and controls, handles mandatory replies, drains and resets without changing GFX startup/authentication invariants. Stock role-negotiation capture remains WP07-001 field acceptance; visible DVD media is explicitly P08.


#### From `## P09 — DVD SPU subtitles, highlights and interactive navigation`

- [x] **WP09-001 — Platform-neutral SPU core.** Adapt DvdSpuAssembler, DvdSpuDecoder, compositor, highlight, palette and related bounded core types with preserved license/source provenance. Replace Android Bitmap publishing with the shared browser bitmap contract.
  **Acceptance:** The upstream pure-core SPU vectors plus browser-adapter tests pass without adding Android runtime dependencies.
  **Status r11:** PASS_LOCAL.
  **Evidence:** `docs/parity/p09/REPORT.md`, `docs/parity/p09/VALIDATION.md`.

- [x] **WP09-002 — Full SPU control behavior.** Support fragment reassembly, RLE fields, display/stop/forced commands, authored coordinates, CLUT, alpha, CHG_COLCON region palettes and selected/activated button colors.
  **Acceptance:** Pixel/hash vectors cover normal and region palettes, truncated input and control loops; clears do not resurrect an old frame.
  **Status r11:** PASS_LOCAL.
  **Evidence:** `docs/parity/p09/REPORT.md`, `docs/parity/p09/VALIDATION.md`.

- [x] **WP09-003 — Correct subtitle enable semantics.** Handle DVD physical SPU selection and disable flags independently of ordinary-video DVB PID commands and broadcast Off. Permit authored menu highlights when title subtitles are off.
  **Acceptance:** Menu navigation stays visible with title subtitles disabled; a forced movie SPU is not shown against an authoritative Off policy unless an explicitly supported policy says otherwise.
  **Status r11:** PASS_LOCAL.
  **Evidence:** `docs/parity/p09/REPORT.md`, `docs/parity/p09/VALIDATION.md`.

- [x] **WP09-004 — Generation-correct scheduling.** Retain queued future SPU events across repeated same-CLUT/highlight commands; invalidate only on genuine session/stream/epoch changes. Recompose the currently presented frame, not a future buffered subtitle.
  **Acceptance:** Repeated CLUT and rapid navigation cannot cancel every pending subtitle, display a future menu or replay a cleared image.
  **Status r11:** PASS_LOCAL.
  **Evidence:** `docs/parity/p09/REPORT.md`, `docs/parity/p09/VALIDATION.md`.

- [x] **WP09-005 — Aspect and display alignment.** Map 720-wide PAL/NTSC subtitle canvases, sample/display aspect, preview and Fill/Fit/Stretch transforms to the same visible video rectangle.
  **Acceptance:** Highlight rectangles and authored buttons align in all supported display modes without shrinking the video when the OSD hides.
  **Status r11:** PASS_LOCAL.
  **Evidence:** `docs/parity/p09/REPORT.md`, `docs/parity/p09/VALIDATION.md`.

- [x] **WP09-006 — Remote and mouse interaction.** Send DVD D-pad/Select/Back/Menu/chapter actions to the server VM using supported native/public interfaces. Map pointer coordinates only through a verified DVD hit-test contract; unsupported pointer selection must not pretend to work.
  **Acceptance:** Root, language submenu, title menu, chapter and return transitions work; the long-press browser overlay still opens without clicking an authored button underneath.
  **Status r11:** PASS_LOCAL.
  **Evidence:** `docs/parity/p09/REPORT.md`, `docs/parity/p09/VALIDATION.md`.


#### From `## P10 — Disc sources, title selection and library metadata`

- [x] **WP10-001 — Disc source taxonomy.** Separate VIDEO_TS directories, a parent folder, already-mounted images, ISO files, individual VOBs, imported MKVs and BDMV. Resolve paths through authorized MediaFiles, not arbitrary user-supplied paths.
  **Acceptance:** Each input form has a documented supported route or exact unsupported stage; a VOB/MKV is not mislabeled a navigable DVD.
  **Status r12:** PASS_LOCAL. Source taxonomy is implemented for VIDEO_TS, parent/mounted roots, ISO, drive, VOB, MKV and BDMV. Only SageTV-authorized MediaFiles are inspected; VOB/MKV remain ordinary media.
  **Evidence:** `docs/parity/p10/REPORT.md`, `docs/parity/p10/VALIDATION.md`.

- [x] **WP10-002 — Path and duplicate-name safety.** Audit percent decoding, spaces, plus signs, Unicode, case sensitivity, UNC/mapped roots and basename fallback. Require an unambiguous match rather than selecting the first same-name recording.
  **Acceptance:** Two identically named files in different folders cannot be confused; nonexistent paths never launch unrelated media.
  **Status r12:** PASS_LOCAL. Literal plus/percent/Unicode decoding and stale-root suffix matching are tested. Basename-only fallback is forbidden and duplicate-name ambiguity fails closed.
  **Evidence:** `docs/parity/p10/REPORT.md`, `docs/parity/p10/VALIDATION.md`.

- [x] **WP10-003 — ISO mount boundary.** Detect and report native stock-server ISO mount prerequisites separately from browser/DVD decoding. Do not add sudo/root or silently change container privileges. Evaluate a plugin-owned read-only route only as an explicit architecture task.
  **Acceptance:** The supplied earlier ISO-mount failure is not hidden behind a generic decoder error; VIDEO_TS remains independently testable.
  **Status r12:** PASS_LOCAL. ISO is reported at the stock-server mount prerequisite stage. The plugin does not mount, elevate, call sudo/root or alter container privileges; VIDEO_TS remains independently identifiable.
  **Evidence:** `docs/parity/p10/REPORT.md`, `docs/parity/p10/VALIDATION.md`.

- [x] **WP10-005 — Movie-only compatibility option.** Design an explicitly labeled main-feature/title conversion option only after actual FFmpeg dvdvideo/library capability probing. Keep it separate from native-menu playback and optional Core transform negotiation.
  **Acceptance:** Movie-only mode never claims menu parity; absent libraries produce a clear capability message rather than silent fallback to concatenated VOBs.
  **Status r12:** PASS_LOCAL. Runtime probing requires FFmpeg dvdvideo plus libdvdread/libdvdnav. Movie-only planning requires an explicit successfully probed title and explicitly reports interactiveMenus=false and automaticMainFeatureSelection=false.
  **Evidence:** `docs/parity/p10/REPORT.md`, `docs/parity/p10/VALIDATION.md`.

- [x] **WP10-006 — Invalid imported metadata.** Detect impossible duration/stream metadata without modifying the library automatically. Offer a narrow documented repair path with user approval and backup requirements; broad reindex is not a playback side effect.
  **Acceptance:** A 1 ms imported duration is reported as server metadata, not treated as the user’s intended seek; history and recordings stay untouched.
  **Status r12:** PASS_LOCAL. Read-only metadata health detects 1 ms/implausible durations and missing stream metadata. It never repairs, seeks from, reindexes or rewrites SageTV metadata automatically.
  **Evidence:** `docs/parity/p10/REPORT.md`, `docs/parity/p10/VALIDATION.md`.

- [x] **WP10-007 — Disc scope and unsupported media.** Keep Blu-ray/BDMV, BD-J, encrypted-disc handling and secure/DRM playback separate from proven DVD work. Carry upstream-uncommissioned items as pending scope, not completed fixes.
  **Acceptance:** The support table explicitly distinguishes DVD Native, movie-only, ISO environment prerequisites and out-of-scope disc/DRM features.
  **Status r12:** PASS_LOCAL. Support scope explicitly separates native DVD, movie-only explicit-title compatibility, ISO environment prerequisites, ordinary VOB/MKV, and unsupported Blu-ray/BDMV/BD-J/encrypted/DRM media.
  **Evidence:** `docs/parity/p10/REPORT.md`, `docs/parity/p10/VALIDATION.md`.
**Phase exit gate:** Disc input and metadata handling is deterministic and safe; environment limitations are explicit, and movie-only conversion is not substituted for interactive DVD.


#### From `## P11 — Seek, Comskip, growing files and sustained buffering`

- [x] **WP11-001 — Eliminate guessed time-to-byte seeks.** Replace the inherited proportional-byte fallback with a validated timestamp/index seek strategy for VBR and remote/pipe sources. Explicitly retain keyframe limitations where video is copied.
  **Acceptance:** Large forward/backward targets and tail seeks land within a documented measured tolerance; no guessed offset is reported as frame-accurate.
  **Status r14:** PASS_LOCAL. Pipe MPEG-TS seeks use observed video PES PTS anchors plus a bounded post-input FFmpeg residual; non-indexable sources feed from byte zero instead of a proportional byte guess.
  **Evidence:** `tests/P11TimelineSmoke.java`, `docs/parity/p11/REPORT.md`, `docs/parity/p11/VALIDATION.md`.

- [x] **WP11-002 — Stable seek and FLUSH timeline.** Carry the last proven time during bounded transitional states, and apply the mux-end versus epoch-start correction only to actual ordinary-Push paths that need it.
  **Acceptance:** Rapid skips/Comskip cannot target zero or repeatedly back up; DVD and direct-source clocks do not receive an irrelevant Push offset.
  **Status r14:** PASS_LOCAL. Browser/server same-generation clock regressions are bounded at the last proven time; explicit new seek generations reset the floor, and DVD SEEK remains stock-VM-owned.
  **Evidence:** `tests/test-miniclient-playback.js`, `src/main/java/org/opensagetv/webplayer/MiniClientMediaBridge.java`, `docs/parity/p11/VALIDATION.md`.

- [x] **WP11-003 — Public server seek ownership.** Separate absolute recording seeks, VM chapter/navigation and browser-local buffered time. Use context-specific public Seek/Watch APIs when server ownership is required.
  **Acceptance:** The intended MiniClient alone moves; no private commissioning events 230–233, wrong UI context or duplicate EDL skip is emitted.
  **Status r14:** PASS_LOCAL. Ordinary MiniClient seek remains server command 29, DVD navigation remains the server VM, simple-player seeks remain local/direct, and Comskip serializes one logical skip per EDL boundary. No private 230–233 event path exists.
  **Evidence:** `src/main/java/org/opensagetv/webplayer/MiniClientMediaBridge.java`, `src/main/webapp/js/commercial-skip.js`, `tests/test-commercial-skip.js`.

- [x] **WP11-004 — Growing and completed EOF.** Use available server recording state, segment growth and bounded tail rechecks. Handle real live program/PID/format transitions and exact completed EOF.
  **Acceptance:** Temporary EOF does not end a recording still being written; completed files do not buffer forever; old source state cannot leak into the next program.
  **Status r14:** PASS_LOCAL. RecordingFollower retains active EOF waits/segment rollover, adds a bounded final-tail settle after recording completion, and rejects source shrink/replacement.
  **Evidence:** `tests/HlsRuntimeSmoke.java`, `tests/P11TimelineSmoke.java`, `docs/parity/p11/VALIDATION.md`.

- [x] **WP11-005 — Quick start then reserve.** Preserve minimal first-play delay with separate 30–600-second configured reserve targets. Validate continuous TS byte-resume and HLS refill while playing and paused, accounting for browser quota and the real live edge.
  **Acceptance:** An actual browser sustains playback well beyond the initial buffered window; pausing fills available reserve without resuming itself.
  **Status r14:** PASS_LOCAL. Startup remains one/small segments then expands to the configured reserve; paused refill, quota reduction, loader wakeup and 240-second producer continuation tests pass.
  **Evidence:** `tests/test-miniclient-playback.js`, `tests/HlsRuntimeSmoke.java`, `docs/parity/p11/VALIDATION.md`.

- [x] **WP11-006 — Progress-aware recovery.** Classify source/read, probe, parser, browser decode, encoder, audio, quota and transport errors. Do not restart while useful reads or decoding progress continue; use bounded, reason-specific retries and same-position fallback.
  **Acceptance:** A slow or cold source is not repeatedly discarded; malformed media and genuine stalled producers still fail within documented bounds.
  **Status r14:** PASS_LOCAL. Recovery records a reason class, keeps the six-attempt budget, and requires both decode and source-read stagnation before producer restart. Existing browser/network/media local retries remain bounded.
  **Evidence:** `src/main/webapp/js/miniclient-playback.js`, `tests/test-miniclient-playback.js`.

- [x] **WP11-007 — Cache and spool lifecycle.** Scope probe/seek hints to exact file identity and invalidate on growth/changes. Bound per-session and global output, active readers and idle producers; preserve byte-resume contracts while cleaning retired epochs.
  **Acceptance:** Long recordings, concurrent clients and low disk cannot consume unbounded resources or serve overwritten offsets as original bytes.
  **Status r14:** PASS_LOCAL. PTS seek evidence is session-local, source shrink invalidates byte identity, and existing per-session bytes/global stream count/disk-space/idle reaper/delayed-retirement limits remain enforced.
  **Evidence:** `tests/P11TimelineSmoke.java`, `src/main/java/org/opensagetv/webplayer/HlsSessionManager.java`, `src/main/java/org/opensagetv/webplayer/ContinuousFilePump.java`.


#### From `## v3.2.23 real-parameter MPEG-2/HLS field test — complete locally`

- [x] Keep H.264 compatibility fallback at Source resolution/FPS and skip Auto deinterlace for probed progressive sources.

- [x] Add codec-test D/E fixtures using MPEG-2 Main 1280×720p59.94 plus AC-3 5.1/stereo source tracks matching the supplied recording parameters.

- [x] Verify D output remains MPEG-2 1280×720p59.94 with AAC stereo and E becomes H.264 1280×720p59.94 with AAC stereo.
