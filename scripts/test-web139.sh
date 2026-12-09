#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
bash scripts/test-web138.sh
node tests/test-miniclient-core.js
mkdir -p build/manual/test-classes
javac --release 8 -cp build/manual/classes -d build/manual/test-classes tests/StartupPhasesSmoke.java tests/EncoderProbeLeaseSmoke.java
java -cp build/manual/classes:build/manual/test-classes org.opensagetv.webplayer.StartupPhasesSmoke
java -cp build/manual/classes:build/manual/test-classes org.opensagetv.webplayer.EncoderProbeLeaseSmoke
