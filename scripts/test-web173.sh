#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
python3 workspace.py >/dev/null
BUILD="$ROOT/../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual"
TESTS="$ROOT/../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/web173-tests"
mkdir -p "$TESTS"
CP="$BUILD/classes:$TESTS:${SERVLET_API_JAR:-/usr/share/java/servlet-api.jar}:$(python3 scripts/prepare-websocket.py)"
javac --release 8 -cp "$CP" -d "$TESTS" tests/MediaUrlPathSmoke.java tests/DiscSourceSmoke.java
java -Djava.io.tmpdir="$TESTS" -cp "$CP" org.opensagetv.webplayer.MediaUrlPathSmoke
java -Djava.io.tmpdir="$TESTS" -cp "$CP" org.opensagetv.webplayer.DiscSourceSmoke "${TEST_FFMPEG:-/usr/bin/ffmpeg}"
bash scripts/test-web170.sh
