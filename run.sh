#!/usr/bin/env bash
set -euo pipefail
project_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
if [[ -n "${ANALYZER_PYTHON:-}" ]]; then
    analyzer_python="$ANALYZER_PYTHON"
elif [[ -x "$project_dir/.venv/bin/python" ]]; then
    analyzer_python="$project_dir/.venv/bin/python"
elif [[ -x "$project_dir/../../.venv/bin/python" ]]; then
    analyzer_python="$project_dir/../../.venv/bin/python"
else
    echo 'No project virtual environment found. Follow README.md to install dependencies.' >&2
    exit 1
fi
export MPLCONFIGDIR="$project_dir/.cache/matplotlib"
mkdir -p "$MPLCONFIGDIR"
cd -- "$project_dir"
exec "$analyzer_python" analyze.py
