#!/usr/bin/env bash
# Runs the Tinda browser tests against a local copy of the site and a local sync server.
# Needs: python3 with playwright, node (for wrangler), and Chrome or Playwright's Chromium.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SITE="$(mktemp -d)"; WEB=8000; API=8787
cp -r "$ROOT/tinda" "$ROOT/shared" "$ROOT/puhunan" "$ROOT/guides" "$ROOT/index.html" "$SITE/" 2>/dev/null || true
cp "$ROOT"/favicon.* "$ROOT"/icon-*.png "$ROOT"/apple-touch-icon.png "$SITE/" 2>/dev/null || true
cp "$ROOT/sync/node_modules/axe-core/axe.min.js" "$SITE/axe.js"
sed -i "s#const SYNC_URL='[^']*';#const SYNC_URL='http://127.0.0.1:$API';#" "$SITE/tinda/app.js"
sed -i "s#connect-src 'self'#connect-src 'self' http://127.0.0.1:$API#" "$SITE/tinda/index.html"
cd "$ROOT/sync"; rm -rf .wrangler
npx wrangler d1 migrations apply tinda --local >/dev/null 2>&1
WRANGLER_SEND_METRICS=false npx wrangler dev --port $API --ip 127.0.0.1 >/tmp/tinda-wrangler.log 2>&1 & W=$!
(cd "$SITE" && exec python3 -m http.server $WEB >/tmp/tinda-http.log 2>&1) & H=$!
trap 'kill $W $H 2>/dev/null || true; pkill -f "wrangler dev --port $API" 2>/dev/null || true' EXIT
for i in $(seq 1 40); do curl -fs "http://127.0.0.1:$API/health" >/dev/null 2>&1 && break; sleep 1; done
curl -fs "http://127.0.0.1:$API/health" >/dev/null
python3 -u "$ROOT/tests/test_tinda.py" "$@"
