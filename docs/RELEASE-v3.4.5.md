# Web Client 3.4.5 beta

This update fixes [issue #3](https://github.com/opensagetv-vibe/opensagetv-vibe-WebClient-Plugin/issues/3):
the browser MiniClient previously applied only the alpha channel of SageTV's
GFX command 24 texture blend. A Light-mode STV could therefore rasterize a
dark foreground into a white glyph atlas yet display that atlas as white text.
The browser now modulates source red, green and blue as well as alpha.

The renderer keeps the existing white-blend fast path, signed destination
dimensions, negative-height clipped-copy behavior, retained surfaces and
resize handling. Non-white tint results are cached within a 16 MiB limit for
non-surface images; replacement, line upload, free and renderer reset discard
stale entries. Stock SageTV Core, STV assets, FFmpeg and plugin dependencies
are unchanged.

The pre-fix renderer failed the dark-glyph pixel assertion. The corrected
production Canvas renderer passes Chromium and WebKit synthetic-wire pixel
tests for white and coloured sources, partial/transparent alpha, signed
geometry, copy clipping, mutable surfaces, texture replacement/freeing and
line upload. These are browser-renderer tests, not proof that the reporter's
new STV Light, Dark and SageTV appearances have been exercised. Please
retest those modes, including focused/unfocused labels and guide cells.

Use SageTV's plugin manager to update the platform-matching Web Client
entry, then reload the browser page so its versioned renderer is current.
Linux uses `sagetvwebplayer`; Windows uses `sagetvwebplayerwindows`.
