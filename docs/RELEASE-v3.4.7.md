# Web Client 3.4.7 beta

This follow-up to [issue #5](https://github.com/opensagetv-vibe/opensagetv-vibe-WebClient-Plugin/issues/5) addresses Escape in VS Code's integrated browser. That browser reportedly marks Escape as default-prevented before the page receives it. The Web Client now allows a plain Escape from its focused app through its normal local-control and SageTV Options routing. Other prevented keys and modified shortcuts remain browser-owned; user mappings, Backspace, and gamepad B are unchanged.

A capture-phase listener reproduces the reported failure against the 3.4.6 source. The correction passes Chromium and WebKit browser tests using a simulated SageTV connection, plus affected input and packaging checks. Actual VS Code/Guide verification remains with the reporter; the fix assumes VS Code still propagates the key event after calling `preventDefault()`.

Install the platform-matching Web Client update through SageTV's plugin manager and reload the browser page. Linux uses `sagetvwebplayer`; Windows uses `sagetvwebplayerwindows`. No SageTV Core, STV, FFmpeg or Android change is included.
