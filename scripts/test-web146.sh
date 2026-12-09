#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
bash scripts/test-web145.sh
mkdir -p build/manual/test-classes
javac --release 8 -cp build/manual/classes -d build/manual/test-classes tests/MiniClientProtocolSmoke.java tests/MiniClientNativeSeekSmoke.java tests/PlaybackStateSmoke.java tests/BufferedSeekSmoke.java
for test in MiniClientNativeSeekSmoke PlaybackStateSmoke BufferedSeekSmoke; do
 java -cp build/manual/classes:build/manual/test-classes "org.opensagetv.webplayer.$test"
done
node tests/test-playback-experience.js
node tests/test-event-delivery.js
node tests/test-caption-clock.js
servlet="${SERVLET_API_JAR:-/usr/share/java/servlet-api.jar}"
javac --release 8 -cp "build/manual/classes:build/manual/test-classes:$servlet" -d build/manual/test-classes tests/BufferedSeekServletSmoke.java
java -cp "build/manual/classes:build/manual/test-classes:$servlet" org.opensagetv.webplayer.BufferedSeekServletSmoke
