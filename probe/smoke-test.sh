#!/bin/sh
# Smoke-test the probe's --serve mode without a television.
# Usage: sh probe/smoke-test.sh [PORT] [PATH-TO-BINARY]
set -u
PORT=${1:-8099}
BIN=${2:-./probe}
BASE="http://127.0.0.1:$PORT"
fail=0

check() { # name expected actual
  if [ "$2" = "$3" ]; then
    printf 'PASS  %s (%s)\n' "$1" "$3"
  else
    printf 'FAIL  %s: expected %s, got %s\n' "$1" "$2" "$3"
    fail=1
  fi
}

"$BIN" --serve "$PORT" >/dev/null 2>&1 &
PID=$!
# Wait for the socket, up to 5 s.
i=0
while [ $i -lt 50 ]; do
  if command -v curl >/dev/null 2>&1; then
    curl -s -o /dev/null "$BASE/health" && break
  else
    break
  fi
  i=$((i + 1)); sleep 0.1
done

code() { curl -s -o /dev/null -w '%{http_code}' "$@"; }

check "GET /health"       200 "$(code "$BASE/health")"
check "GET /"             200 "$(code "$BASE/")"
check "HEAD /health"      200 "$(curl -s -I -o /dev/null -w '%{http_code}' "$BASE/health")"
check "POST /health"      404 "$(code -X POST -d x=1 "$BASE/health")"
check "GET /nope"         404 "$(code "$BASE/nope")"
check "GET /healthz"      404 "$(code "$BASE/healthz")"
check "GET /health/info"  404 "$(code "$BASE/health/info")"
check "GET /health?x=1"   200 "$(code "$BASE/health?x=1")"
check "HEAD /healthz"     404 "$(curl -s -I -o /dev/null -w '%{http_code}' "$BASE/healthz")"
check "8 KiB path"        404 "$(code "$BASE/$(printf 'a%.0s' $(seq 8000))")"

body=$(curl -s "$BASE/health")
case "$body" in
  '{"probe":"ok"'*) printf 'PASS  /health body shape\n' ;;
  *) printf 'FAIL  /health body: %s\n' "$body"; fail=1 ;;
esac

kill "$PID" 2>/dev/null
wait "$PID" 2>/dev/null
exit $fail
