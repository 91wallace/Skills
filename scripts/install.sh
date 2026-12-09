#!/usr/bin/env bash
set -euo pipefail
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if command -v python3 >/dev/null 2>&1 && python3 -c 'import sys; assert sys.version_info >= (3, 10); import yaml' 2>/dev/null; then
  exec python3 "$script_dir/install.py" "$@"
elif command -v python >/dev/null 2>&1 && python -c 'import sys; assert sys.version_info >= (3, 10); import yaml' 2>/dev/null; then
  exec python "$script_dir/install.py" "$@"
elif command -v py >/dev/null 2>&1 && py -3 -c 'import sys; assert sys.version_info >= (3, 10); import yaml' 2>/dev/null; then
  exec py -3 "$script_dir/install.py" "$@"
else
  echo 'Python 3.10+ with PyYAML required. Install scripts/requirements-dev.txt into your active Python, then retry.' >&2
  exit 1
fi
