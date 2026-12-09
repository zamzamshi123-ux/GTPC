#!/usr/bin/env bash
# Downloads the files the build needs into deps/<name>/ (gitignored) and checks them against their sha256s: the list
# and the downloading are tools/fetch-deps.py's, which runs the same on Windows (`py -3 tools\fetch-deps.py`).
set -euo pipefail
cd "$(dirname "$0")/.."
exec "$(command -v python3 || command -v python)" tools/fetch-deps.py "$@"
