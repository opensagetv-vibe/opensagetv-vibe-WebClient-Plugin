# Web Client 3.4.1 beta

This update fixes default MiniClient startup when SageTV's advertised hostname
cannot resolve inside its Docker container. Server-hosted Jetty now uses
loopback after the public SageTV API confirms it is in the server process.
Explicit server addresses/ports and remote deployments keep their destination.
Startup errors now identify the endpoint, stage and exception type.

Update OpenSageTV Vibe Web Client through SageTV's plugin manager. Apply any
requested restart when recordings and viewers are idle, then reload the Web
Client page. Remove an old explicit `server=sagetest` URL parameter if the
intention is to connect to the SageTV server hosting the page. The existing
`?server=127.0.0.1` override remains available for same-container troubleshooting.
Keep the platform-matching Vibe FFmpeg Plugin 0.1.42 or newer compatible release;
this connection fix does not require changing the Docker image or stock Core.

The release uses the same WAR qualified on an unmodified stock SageTV test
server: Chromium and WebKit each rendered and controlled the UI with default
and explicit-address connections, and an explicit DNS failure returned its
actual cause without connecting to another server. Focused startup/protocol/
authentication/recovery, Java8 packaging and PWA checks pass. The reporter's
specific Unraid/GTX 1660 setup still needs field retest. Existing GPU and playback
qualifications retain their original platform/revision limits.

## Future NVIDIA GPU transcoding on Unraid

GPU availability is separate from MiniClient connection startup. The original
diagnostics selected software `libx264`; they do not establish a working GPU
encode or the reason hardware was unavailable. The GTX 1660 has H.264 NVENC
hardware, but that alone does not qualify its driver/container/plugin combination.

- Install a host NVIDIA driver compatible with the card and the encoder runtime,
  and use Unraid's NVIDIA Docker integration. A card assigned exclusively to a
  VM is unavailable to the host container.
- Expose the selected GPU UUID and the matching driver video libraries. With
  Unraid's NVIDIA runtime route, the usual settings are Extra Parameters
  `--runtime=nvidia`, `NVIDIA_VISIBLE_DEVICES=GPU-your-actual-UUID`, and
  `NVIDIA_DRIVER_CAPABILITIES=compute,video,utility`. Environment variables alone
  do not provide GPU access when no NVIDIA runtime/device request is active.
- Use container userspace compatible with the hardware-enabled plugin runtime,
  and install/configure the platform-matching Vibe FFmpeg Plugin through SageTV's
  plugin manager. Keep stock Sage.jar and stock FFmpeg unchanged. The proposed
  GPU-ready image remains under review in [upstream PR #1](https://github.com/OpenSageTV/sagetv-dockers/pull/1);
  this Web release does not publish it or require users to switch images.
- Verify actual H.264 NVENC output and the Web Client's effective encoder/decode
  status. `nvidia-smi` alone proves neither NVENC nor NVDEC use. Decode, filters,
  codec support and optional in-place bitrate changes require their own tests;
  they are not implied by one successful encode or another GPU's results.

References: [NVIDIA container device/library selection](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/docker-specialized.html),
[NVIDIA codec support matrix](https://developer.nvidia.com/video-encode-decode-support-matrix),
[Unraid host NVIDIA setup](https://docs.unraid.net/guides/frigate-on-unraid/#nvidia-runtime-and-driver).
