#!/bin/sh
# Smoke-test the probe's --serve mode without a television.
# Usage: sh probe/smoke-test.sh [PORT] [PATH-TO-BINARY]
#
# The probe must answer on the port itself. A server that already owns the port
# is not the probe: a binary that exits at once or never answers is a failure
# even when something else replies on that port.
set -u
PORT=${1:-8099}
BIN=${2:-./probe}
BASE="http://127.0.0.1:$PORT"
fail=0

if ! command -v curl >/dev/null 2>&1; then
  printf 'FAIL  curl is required and was not found\n'
  exit 2
fi
if [ ! -f "$BIN" ] || [ ! -x "$BIN" ]; then
  printf 'FAIL  probe binary is missing or not executable: %s\n' "$BIN"
  exit 2
fi

# Refuse a port that another server already answers on: the checks would
# describe that server, not the probe.
if curl -s -o /dev/null --max-time 2 "$BASE/"; then
  printf 'FAIL  port %s is already in use; choose another port\n' "$PORT"
  exit 2
fi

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
# Wait for the probe's socket, up to 5 s. Stop early when it dies, so a busy
# port is reported instead of testing whichever server already holds it.
ready=0
i=0
while [ $i -lt 50 ]; do
  if ! kill -0 "$PID" 2>/dev/null; then
    break
  fi
  if curl -s -o /dev/null "$BASE/health"; then
    # Give an exiting probe time to be reaped before trusting the answer.
    sleep 0.2
    if ! kill -0 "$PID" 2>/dev/null; then
      break
    fi
    ready=1
    break
  fi
  i=$((i + 1)); sleep 0.1
done

if [ "$ready" -ne 1 ]; then
  if kill -0 "$PID" 2>/dev/null; then
    printf 'FAIL  probe answered nothing on port %s within 5 s\n' "$PORT"
  else
    printf 'FAIL  probe exited before answering on port %s\n' "$PORT"
  fi
  kill "$PID" 2>/dev/null
  wait "$PID" 2>/dev/null
  exit 1
fi

code() { curl -s -o /dev/null -w '%{http_code}' "$@"; }

check "GET /health"       200 "$(code "$BASE/health")"
check "GET /"             200 "$(code "$BASE/")"
check "HEAD /health"      200 "$(curl -s -I -o /dev/null -w '%{http_code}' "$BASE/health")"
check "POST /health"      404 "$(code -X POST -d x=1 "$BASE/health")"
check "GET /nope"         404 "$(code "$BASE/nope")"
check "8 KiB path"        404 "$(code "$BASE/$(printf 'a%.0s' $(seq 8000))")"

body=$(curl -s "$BASE/health")
case "$body" in
  '{"probe":"ok"'*) printf 'PASS  /health body shape\n' ;;
  *) printf 'FAIL  /health body: %s\n' "$body"; fail=1 ;;
esac

kill "$PID" 2>/dev/null
wait "$PID" 2>/dev/null
exit $fail
