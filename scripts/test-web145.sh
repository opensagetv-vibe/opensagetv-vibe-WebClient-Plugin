#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
bash scripts/test-web139.sh
javac --release 8 -cp ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/classes -d ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes tests/HardwareProbeDedupSmoke.java tests/HardwarePipelineSmoke.java tests/TranscoderPluginResolutionSmoke.java tests/BrowserPrepareSmoke.java tests/StartupReadinessSmoke.java
for test in HardwareProbeDedupSmoke HardwarePipelineSmoke TranscoderPluginResolutionSmoke BrowserPrepareSmoke StartupReadinessSmoke; do
  java -cp ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/classes:../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes "org.opensagetv.webplayer.$test"
done
python3 scripts/verify-mobile-package.py
python3 tests/test-build-info.py --exact-artifacts
servlet="${SERVLET_API_JAR:-/usr/share/java/servlet-api.jar}"
javac --release 8 -cp "../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/classes:$servlet" -d ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes tests/HlsControlProfileSmoke.java
java -cp "../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/classes:../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes:$servlet" org.opensagetv.webplayer.HlsControlProfileSmoke
