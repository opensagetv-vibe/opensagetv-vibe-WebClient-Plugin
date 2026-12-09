#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
node tests/test-websocket-loader.js
node tests/test-websocket-http-loader.js
node tests/test-mpegts-streaming.js
node tests/test-miniclient-playback.js
node tests/test-compact-stats.js
python3 tests/test-websocket-package.py
mkdir -p build/manual/test-classes
cp="build/manual/classes:/usr/share/java/servlet-api.jar:$(python3 scripts/prepare-websocket.py)"
javac --release 8 -cp "$cp" -d build/manual/test-classes tests/WebSocketMediaSmoke.java
java -cp "$cp:build/manual/test-classes" org.opensagetv.webplayer.WebSocketMediaSmoke
if [[ "${RUN_BROWSER_TESTS:-0}" == 1 ]]; then
 export SAGETV_ARTIFACT_DIR="${SAGETV_ARTIFACT_DIR:-$PWD/artifacts/active/WEB-135}"
 for test in browser-websocket-settings browser-compact-stats browser-buffer-settings browser-settings-parity browser-pwa; do
  /opt/opensagetv-vibe/web-python/bin/python "tests/$test.py"
 done
fi
