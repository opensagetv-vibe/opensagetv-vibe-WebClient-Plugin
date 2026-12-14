#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes
cp=../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/classes:../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes
for test in LiveRolloverSmoke MiniClientProtocolSmoke MiniClientEndOfStreamSmoke MiniClientNativeSeekSmoke StockClientPlaybackSmoke; do
  javac --release 8 -cp "$cp" -d ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes "tests/$test.java"
  java -cp "$cp" "org.opensagetv.webplayer.$test"
done
javac --release 8 -cp "$cp" -d ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes tests/LiveTailPrerollRuntimeSmoke.java
java -cp "$cp" org.opensagetv.webplayer.LiveTailPrerollRuntimeSmoke /usr/bin/ffmpeg
node tests/test-miniclient-core.js
node tests/test-miniclient-playback.js
