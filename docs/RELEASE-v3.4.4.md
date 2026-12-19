# Web Client 3.4.4 beta

This release keeps Continuous HTTP MPEG-TS as the default browser transport.
Eligible completed single-file HLS, HTTP MPEG-TS and WebSocket sessions can
share one FFmpeg/MIM Direct producer. Ineligible sources and settings, or a
missing/older provider, retain the existing Web producer. Stock SageTV Core
and bundled FFmpeg are unchanged.

For an opted-in growing-recording HLS session, a one-use loopback media feed
leaves FFmpeg stdin available for same-encoder bitrate commands. On the stock
`.232` test server, a QSV Chrome run measured 2545, 1935 and 2501 kb/s for
2500, 2000 and 2500 kb/s requests while keeping one encoder process and
recovering a seek. This is a scoped QSV result, not a claim for every GPU.
Older or unsupported providers keep fixed-bitrate or stream-switching fallback.
The runtime-rate option remains off by default.

Caption handling renews identical CEA-608 cues after seek and clears cues on
silence. The installed RX5500 Chromium/WebKit checks passed. The affected
source/package and desktop-browser suite passed for the release candidate.

At the user's direction, a physical iPhone/Safari test is skipped for this
release. Desktop WebKit is not a substitute for native Safari, VPN playback,
or A/V synchronization on the phone. Those rows remain unverified.

Use the SageTV plugin manager to update. A platform-matching FFmpeg Plugin
0.1.42 or newer supports ordinary transcoding; the new optional shared-MIM
path requires its advertised capability and falls back when it is absent.
After updating, reload the Web page so its versioned shell is current.
