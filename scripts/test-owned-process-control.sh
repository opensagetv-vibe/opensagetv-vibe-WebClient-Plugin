#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
provider=/workspace/opensagetv-vibe-FFmpeg-Plugin/tmp/build/process-api-test-classes
test -f "$provider/org/opensagetv/vibe/ffmpeg/OwnedProcessControl.class"
mkdir -p ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/process-control-test-classes
javac --release 8 -cp "$provider" -d ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/process-control-test-classes \
  src/main/java/org/opensagetv/webplayer/OwnedProcessControlBridge.java tests/OwnedProcessControlSmoke.java
java -cp "../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/process-control-test-classes:$provider" org.opensagetv.webplayer.OwnedProcessControlSmoke
