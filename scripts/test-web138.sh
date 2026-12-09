#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
provider="${SAGETV_FFMPEG_PLUGIN_JAR:-../opensagetv-vibe-FFmpeg-Plugin/dist/dev/SageTVFFmpegPlugin.jar}"
if [[ ! -f "$provider" && -f /workspace/ffmpeg-plugin/dist/dev/SageTVFFmpegPlugin.jar ]]; then provider=/workspace/ffmpeg-plugin/dist/dev/SageTVFFmpegPlugin.jar; fi
test -f "$provider"
mkdir -p build/manual/test-classes
javac --release 8 -cp build/manual/classes -d build/manual/test-classes tests/RemoteStartupSmoke.java tests/BufferAdaptiveBridgeSmoke.java
java -cp "build/manual/classes:build/manual/test-classes:$provider" org.opensagetv.webplayer.RemoteStartupSmoke
java -cp build/manual/classes:build/manual/test-classes org.opensagetv.webplayer.RemoteStartupSmoke
java -cp "build/manual/classes:build/manual/test-classes:$provider" org.opensagetv.webplayer.BufferAdaptiveBridgeSmoke
node tests/test-miniclient-playback.js
node tests/test-mpegts-streaming.js
node tests/test-settings-parity.js
python3 -m py_compile tests/remote_link.py tests/installed-websocket.py tests/report-remote-startup.py
python3 tests/test_remote_link.py
