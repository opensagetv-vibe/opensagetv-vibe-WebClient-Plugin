# Optional stock-plugin DVD provider

WP15-002 depends on Client Extension VCE-026 and FFmpeg DVD-WEB-001. It is
an optional public-plugin contract, not the historical modified-Core DVD
contract. Stock Sage.jar, Core natives and stock FFmpeg remain unchanged.

## Selection and ownership

Both browser preferences default off: `companionDvd` enables the existing
optional navigator controls; `companionDvdTransform` requests the new profile
on the next DVD load. The selected Web UI must separately have its supported
Client Extension navigator hook enabled by the administrator. The browser
does not change server/global settings.

The server's existing owned DVD mode remains authoritative. Only `transcode`
can use the new browser profile. `native` and `copy` retain native MPEG-PS for
this profile; revision5 does not inherit Android's Copy/SPU-remapping support.
Feature bitrate, encoder and processing follow provider policy, not a second
Web encoder. Ordinary Web/native DVD quality settings remain unchanged.

The Client Extension owns the stock public DVD navigator, disc/ISO lifetime,
title/chapter/seek/menu state and original media command socket. The existing
FFmpeg plugin owns one finite MIM transform and its job-local INI/process
lifetime. The Web Client accepts its typed H.264/AAC MPEG-TS and packages it
as HLS with `-c:v copy -c:a copy`; it does not probe a second GPU or encode
the video again. Interactive menus still use the native MPEG-PS consumer.
For this packaging-only step, the provider supplies its installed modern
FFmpeg engine through a fixed zero-argument public capability. Using the
general MIM launcher here would allow global `mode=always` policy to turn a
Copy request into another encode. The new capability bypasses that rewrite
only for closed H.264/AAC packaging; provider encoding and native DVD still
use their existing MIM/launcher paths. Missing capability recovers to Native.

## Per-load negotiation

The existing bounded LAN endpoint `/vibe/dvd/client` accepts the exact
MiniClient identity. A GET with `profile=web-mpegts-v1` offers that profile
and the current load's opaque challenge. The Web owner acknowledges revision5
and the exact profile/challenge once. Missing or older providers fall back to
revision4 `web-mpegps-v1` or ordinary native playback. A timed-out mutation is
unknown and is never automatically replayed. Bookmark discovery is optional:
its failure cannot erase an already acknowledged representation.

Revision1..3 Android and revision4 native browser behavior remain separate.
Acknowledged browser profiles cannot be switched inside an existing lease.
Challenges are not exported in browser diagnostics. Disable, Stop and source
replacement retire the lease and its owned resources.

## Typed media representation

The existing OPENURL carries this closed profile, not an external URL/path:

```text
push:dvd?disc_transport=dvd_mpegts_v1&format=mpegts&clock=nav_v1&spu_ids=32,34&profile=web-mpegts-v1&audio_ids=129,128
```

Only an acknowledged revision5 load accepts it. Duplicate/unknown fields,
unknown profiles and invalid/duplicate/out-of-range identities are rejected.
Inventory must come from this transform's bounded FFmpeg input header, not
language guesses or generated dense ordinals. Audio IDs retain input-stream
order; SPU IDs are physically sorted to match the provider's explicit maps.
An unavailable/incomplete map uses native fallback rather than wrong audio or
subtitles. The job emits H.264, AAC and DVB-converted SPUs, with TS PID start
256: video `0x100`, audio from `0x101`, then mapped SPUs.

DVD audio selectors resolve to physical source IDs before choosing a remux
audio ordinal. A midstream audio change uses source-owned native recovery;
it never silently selects another language. Transformed SPUs reuse the existing
DVB decoder and dedicated DVD cue owner/canvas, with an independent decoder-
relative presentation clock. Native palettes/highlights/SPU composition remain
in the original MPEG-PS path. Off, FLUSH and replacement clear stale cues.

`clock=nav_v1` means NEWCELL/SETSTC from the navigator own the title clock.
Transcoder-relative TS PES timestamps must never rebase a seek/chapter to
title zero. Native PS continues to use its original A/V-PTS anchoring rules.

## Recovery and limits

A bounded one-shot POST on the same lease can request native fallback. The
receiver only queues work onto that exact player's pump; it never waits for
a media command on the HTTP/media-reader call chain. Invalid/stale/retired
leases cannot control a replacement session. Provider failure, missing service,
unsupported representation or copy-only remux startup failure keeps/reconstructs
native playback through the owned navigator, not MCP production controls.

The legacy `extendedCoreDvd`/`transformedMainFeature` capability flags remain
false: they describe unsupported private Core extensions. The separate
`companionDvdTransformedProfileSupported` names this optional plugin profile;
actual per-load `dvd.representation` and HLS `inputMode`/`encoder` prove which
path ran. `encoder=copy` describes Web packaging, not provider hardware proof.

Qualification is impact-based stock232 Chromium/WebKit and regression evidence
under `artifacts/results/WP15-002/`. This is not all-disc, physical iPhone,
Windows, casting or Android qualification, and it does not authorize publication.
