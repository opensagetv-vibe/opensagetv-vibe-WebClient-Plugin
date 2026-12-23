# Web Client 3.4.6 beta

This update fixes [issue #5](https://github.com/opensagetv-vibe/opensagetv-vibe-WebClient-Plugin/issues/5): the physical Escape key now sends SageTV Options (29), which opens the Guide options panel. Previously it sent Back (75), or render-only mode intercepted it to reveal the browser toolbar. Shift+Escape now reveals that toolbar. Backspace and gamepad B remain Back, and explicit user key mappings retain priority.

Chromium and WebKit command-routing checks pass with a simulated SageTV connection. The reporter's physical keyboard/Guide retest remains open; these checks do not establish field verification. No SageTV Core, STV, FFmpeg or Android client change is included.

Update the platform-matching Web Client through SageTV's plugin manager, then reload the browser page. Linux uses `sagetvwebplayer`; Windows uses `sagetvwebplayerwindows`. The service-worker cache and MiniClient script revisions are updated so installed web apps fetch the corrected code.
