#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
node tests/test-websocket-loader.js
node tests/test-websocket-http-loader.js
node tests/test-mpegts-streaming.js
node tests/test-miniclient-playback.js
node tests/test-compact-stats.js
python3 tests/test-websocket-package.py
mkdir -p ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes
cp="../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/classes:/usr/share/java/servlet-api.jar:$(python3 scripts/prepare-websocket.py)"
javac --release 8 -cp "$cp" -d ../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes tests/WebSocketMediaSmoke.java
java -cp "$cp:../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual/test-classes" org.opensagetv.webplayer.WebSocketMediaSmoke
if [[ "${RUN_BROWSER_TESTS:-0}" == 1 ]]; then
 export SAGETV_ARTIFACT_DIR="${SAGETV_ARTIFACT_DIR:-$PWD/../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-135}"
 for test in browser-websocket-settings browser-compact-stats browser-buffer-settings browser-settings-parity browser-pwa; do
  /opt/opensagetv-vibe/web-python/bin/python "tests/$test.py"
 done
fi
