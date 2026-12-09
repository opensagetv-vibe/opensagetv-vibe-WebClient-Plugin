# Video-only casting: supported browser boundary

WEB-123 review2026-12-01. This is the browser-only product selected by the user,
not a native iOS sender or a universal receiver application. The button invokes
the platform picker in the original user click; opening it is not proof that a
receiver connected or decoded video. STV graphics and controls are not mirrored.

| Receiver / sender | Current implementation | Remaining boundary |
| --- | --- | --- |
| AirPlay / Safari | `webkitShowPlaybackTargetPicker`, actual wireless-state observation, user cancellation and no-media guards | Actual paired receiver playback must be verified. Native HLS is the applicable existing path; a browser MSE blob alone is not a remotely fetchable media URL. Receiver access to the authenticated media origin is not assumed. |
| Generic Remote Playback | `video.remote.prompt` when exposed by the browser; connecting/connected/disconnected state | API availability is browser-dependent. A successful prompt is not Google Cast SDK integration or receiver compatibility proof. |
| Chromecast / iPhone browser | Unavailable in this browser-only implementation | Google Web Sender does not support iOS. A native sender or a separate receiver/bridge design is required; changing the icon cannot implement this. |
| Chromecast / supported desktop browser | Generic platform route only, if exposed | Google Web Sender SDK is not bundled. Dedicated integration needs HTTPS, receiver-reachable media authorization and its own qualification; do not expose Basic credentials in URLs or bypass Web authentication. |
| Fire TV Matter Casting | Unavailable in this browser-only implementation | Amazon requires sender and content-app integration. No native iOS sender or Fire TV receiver is provided by this WAR. A Fire TV with separate AirPlay support is a different receiver capability, not Matter support. |

No receiver app installation, account registration, authentication change,
credential export, Core modification, second encoder or screen mirroring was
performed during this review. These limits must remain visible rather than
turning a picker or mocked API into an all-receiver PASS.

Primary platform references checked2026-12-01:

- [Apple: custom Safari AirPlay button](https://developer.apple.com/documentation/webkitjs/adding_an_airplay_button_to_your_safari_media_controls)
- [WebKit: MSE and AirPlay-compatible alternative media URLs](https://webkit.org/blog/15036/how-to-use-media-source-extensions-with-airplay/)
- [Google: supported Web Sender platforms and HTTPS](https://developers.google.com/cast/docs/web_sender)
- [Amazon: Matter Casting integration](https://developer.amazon.com/docs/fire-tv/matter-casting-integration)

Available non-phone qualification: `tests/browser-video-cast.py` passes22
Chromium/WebKit DOM assertions with explicitly mocked pickers. It verifies
real click activation, no-media/unsupported/disabled states, wireless-state
updates, cancellation/failure, missing-module fallback and no Watch/Seek/Stop/
encoder mutation. Re-run2026-12-01; no new casting runtime change was necessary.
Physical receiver verification remains unavailable, not failed and not passed.
