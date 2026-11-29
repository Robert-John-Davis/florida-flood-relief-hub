#!/usr/bin/env bash
set -euo pipefail

exec /opt/pyenv/shims/python3 -m pytest /home/antigravity/tests_e2e/ -v "$@"
