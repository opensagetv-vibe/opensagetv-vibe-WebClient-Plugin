#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export PYTHONDONTWRITEBYTECODE=1
python3 "$ROOT/workspace.py" >/dev/null
cd "$ROOT"
BUILD="$ROOT/../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/manual"
TESTS="$ROOT/../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/build/web170-tests"
SERVLET_JAR="${SERVLET_API_JAR:-/usr/share/java/servlet-api.jar}"
mkdir -p "$TESTS"
CP="$BUILD/classes:$TESTS:$SERVLET_JAR:$BUILD/war/WEB-INF/lib/*"
javac --release 8 -cp "$CP" -d "$TESTS" tests/HlsControlProfileSmoke.java tests/MiniClientRecoverySmoke.java tests/MiniClientEndpointSmoke.java tests/MiniClientProtocolSmoke.java tests/MiniClientStartupSmoke.java tests/MiniClientAuthenticationSmoke.java
for name in MiniClientEndpointSmoke MiniClientProtocolSmoke MiniClientStartupSmoke MiniClientAuthenticationSmoke MiniClientRecoverySmoke; do
  java -cp "$CP" "org.opensagetv.webplayer.$name"
done
