# Web Client 3.4.2 beta

Fixes `Media command 16: Illegal character in path` when stock SageTV sends
a recording path containing spaces. This includes the `The Aftermath` path
reported in Community discussion368. Existing encoded paths, literal plus
signs, Windows separators and MediaFile authorization are preserved.

Update OpenSageTV Vibe Web Client through SageTV's plugin manager, complete
any requested server restart when recordings/viewers are idle, then reload
the browser. Recording filenames do not need to change. FFmpeg Plugin0.1.42
remains the minimum dependency; this fix adds no GPU or Docker requirements.

The original connection fix from3.4.1 remains included. Its reporter confirmed
startup now works. Filename regression and affected installed qualification
are tracked as WEB-173/174; the reporter's live-TV retest remains separate.
Earlier platform-specific GPU results retain their recorded scope.

Report: https://github.com/OpenSageTV/Community/discussions/368#discussioncomment-20398161
