#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
bash scripts/test-web138.sh
node tests/test-miniclient-core.js
mkdir -p ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes
javac --release 8 -cp ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/classes -d ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes tests/StartupPhasesSmoke.java tests/EncoderProbeLeaseSmoke.java
java -cp ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/classes:../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes org.opensagetv.webplayer.StartupPhasesSmoke
java -cp ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/classes:../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes org.opensagetv.webplayer.EncoderProbeLeaseSmoke
