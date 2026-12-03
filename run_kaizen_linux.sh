#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 is required to run Kaizen OS." >&2
  exit 1
fi
exec python3 kaizen_server.py
