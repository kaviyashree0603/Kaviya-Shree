#!/usr/bin/env bash
set -euo pipefail

# Run this script from the repository root.
APP_DIR="Cloud-Architecture-Deployment"
LOG_DIR="Linux-Server-Setup/logs"
PID_FILE="$LOG_DIR/app.pid"
APP_LOG="$LOG_DIR/app.log"
VENV_DIR="$APP_DIR/.venv"
PORT="${PORT:-5000}"

say() { printf '[setup] %s\n' "$*"; }
fail() { printf '[error] %s\n' "$*" >&2; exit 1; }

[[ -d "$APP_DIR" ]] || fail "Expected Project 01 folder: $APP_DIR (run from repository root)."
[[ -f "$APP_DIR/requirements.txt" ]] || fail "Missing $APP_DIR/requirements.txt"
[[ -f "$APP_DIR/app.py" ]] || fail "Missing $APP_DIR/app.py"

if ! command -v python3 >/dev/null 2>&1; then
  if command -v apt-get >/dev/null 2>&1; then
    if [[ "$EUID" -eq 0 ]]; then
      apt-get update
      apt-get install -y python3 python3-venv python3-pip curl iproute2
    elif command -v sudo >/dev/null 2>&1; then
      sudo apt-get update
      sudo apt-get install -y python3 python3-venv python3-pip curl iproute2
    else
      fail "Python 3 is missing. Install Python 3, then rerun this script."
    fi
  else
    fail "Python 3 is missing. Install Python 3 for your Linux environment."
  fi
fi

mkdir -p "$LOG_DIR"
python3 -m venv "$VENV_DIR"
"$VENV_DIR/bin/python" -m pip install --upgrade pip
"$VENV_DIR/bin/pip" install -r "$APP_DIR/requirements.txt"

# Stop the previous instance created by this script, if it is still running.
if [[ -f "$PID_FILE" ]]; then
  old_pid="$(cat "$PID_FILE")"
  if [[ "$old_pid" =~ ^[0-9]+$ ]] && kill -0 "$old_pid" 2>/dev/null; then
    kill "$old_pid" || true
    for _ in {1..10}; do
      kill -0 "$old_pid" 2>/dev/null || break
      sleep 1
    done
  fi
  rm -f "$PID_FILE"
fi

say "Starting Project 01 on 127.0.0.1:$PORT"
nohup "$VENV_DIR/bin/python" -m gunicorn --bind "127.0.0.1:$PORT" app:app \
  --chdir "$APP_DIR" >> "$APP_LOG" 2>&1 &
app_pid=$!
printf '%s\n' "$app_pid" > "$PID_FILE"

# Wait briefly and check the health endpoint.
for _ in {1..15}; do
  if curl --fail --silent "http://127.0.0.1:$PORT/health" >/dev/null; then
    say "App is healthy at http://127.0.0.1:$PORT/health (PID $app_pid)"
    say "Log file: $APP_LOG"
    exit 0
  fi
  sleep 1
done

say "Health check did not pass. Recent log output:"
tail -n 40 "$APP_LOG" || true
fail "App did not become healthy. Check the log before retrying."
