# Web Client 3.4.3 beta

This update addresses two distinct reports in [Community discussion 368](https://github.com/OpenSageTV/Community/discussions/368):

- The server-hosted Web MiniClient now connects as a **client UI**. Stock SageTV
  no longer sees its two loopback sockets as a server UI, so new Web sessions
  should receive client setup rather than server setup. Do not answer a server
  wizard on behalf of the Web Client or change `enable_server` as a workaround.
- Playback startup checks the executable actually reached by the stock
  `SageTVTranscoder` launcher. If that launcher delegates to the old bundled
  FFmpeg, the Web plugin selects the compatible FFmpeg plugin runtime instead
  of repeatedly launching an executable that rejects modern options.

The 3.4.1 Docker-hostname connection fix and 3.4.2 media-path-with-spaces fix
remain included. Stock `Sage.jar` and bundled FFmpeg are unchanged. The
platform-matching OpenSageTV Vibe FFmpeg Plugin 0.1.42 or newer is required
for transcoding; this release does not require the proposed GPU Docker image.

The candidate passed source/package validation, the real-socket client-UI
regression, an idle stock `.232` plugin-manager install, and Chromium HLS
playback/seek on the installed test build. Native Windows Playwright WebKit
does not provide the HLS player used by this test and was not counted as a
Safari pass. The reporter's Unraid first-run wizard and all-source playback
retests remain open; GPU encoding on the reporter's GTX 1660 is separate.

Update through SageTV's plugin manager, complete a requested server restart
only when recordings and viewers are idle, and reload the Web page. If the
server was already disabled by answering the prior server wizard, restore its
normal SageTV server setting first. If playback remains black, export a new
diagnostic ZIP immediately after the failure and include the effective
transcoder path and server/plugin versions in the follow-up.
