#!/usr/bin/env bash
# Explicit stock232 owned UI only. Each gate guards activity and restores STV.
set -euo pipefail
cd "$(dirname "$0")/.."
test "${SAGETV_RUN_WEB146_TIMELINES:-}" = 1
for engine in chromium webkit; do
 for stv in sagemc stock; do
  env SAGETV_ALLOW_STOCK_TIMELINE=1 SAGETV_ARTIFACT_DIR="$PWD/../../workspace/opensagetv-vibe-WebClient-Plugin/tmp/active/WEB-146" SAGETV_TIMELINE_TASK=WEB-146 SAGETV_TIMELINE_STV="$stv" SAGETV_BROWSER_ENGINE="$engine" \
   /opt/opensagetv-vibe/web-python/bin/python tests/browser-stock-timeline.py
 done
done
