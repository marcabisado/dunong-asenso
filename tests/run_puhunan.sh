#!/usr/bin/env bash
# Runs the Puhunan browser tests against a local copy of the site.
# Needs: python3 with playwright, and Chrome or Playwright's Chromium. Optional: axe-core in sync/node_modules.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PORT=8001
(cd "$ROOT" && exec python3 -m http.server $PORT >/tmp/puhunan-http.log 2>&1) & H=$!
trap 'kill $H 2>/dev/null || true' EXIT
for i in $(seq 1 20); do curl -fs "http://127.0.0.1:$PORT/puhunan/" >/dev/null 2>&1 && break; sleep 0.5; done
AXE_JS="$ROOT/sync/node_modules/axe-core/axe.min.js"
if [ -z "${AXE:-}" ] && [ -f "$AXE_JS" ]; then export AXE="$AXE_JS"; fi
BASE="http://127.0.0.1:$PORT" python3 -u "$ROOT/tests/test_puhunan.py" "$@"
