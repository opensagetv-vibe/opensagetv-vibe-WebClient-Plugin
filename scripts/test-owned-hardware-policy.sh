#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 workspace.py >/dev/null
build=../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual
mkdir -p "$build/test-classes"
for test in HardwareDeviceBridgeSmoke HardwarePipelineSmoke; do
    javac --release 8 -cp "$build/classes" -d "$build/test-classes" "tests/$test.java"
    java -cp "$build/classes:$build/test-classes" "org.opensagetv.webplayer.$test"
done
