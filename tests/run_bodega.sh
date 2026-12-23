#!/usr/bin/env bash
# Runs the Bodega browser tests against a local copy of the site.
# Usage: tests/run_bodega.sh [stock|flows|count|places|buy|money|backup|reliability|ui|ux]
# Needs: python3 with playwright, and Chrome or Playwright's Chromium. Optional: AXE=path/to/axe.min.js, SHOTS=folder.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PORT=8005
(cd "$ROOT" && exec python3 -m http.server $PORT >/tmp/bodega-http.log 2>&1) & H=$!
trap 'kill $H 2>/dev/null || true' EXIT
for i in $(seq 1 20); do curl -fs "http://127.0.0.1:$PORT/bodega/" >/dev/null 2>&1 && break; sleep 0.5; done
AXE_JS="$ROOT/sync/node_modules/axe-core/axe.min.js"
if [ -z "${AXE:-}" ] && [ -f "$AXE_JS" ]; then export AXE="$AXE_JS"; fi
BASE="http://127.0.0.1:$PORT" python3 -u "$ROOT/tests/test_bodega.py" "$@"
