#!/usr/bin/env bash
# Checks the stubs, and code that uses them. Needs uv. The first run installs InvenioRDM into .venv.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
if [[ ${1:-} == test ]]; then shift; fi # as in the other oarepo libraries
env -u VIRTUAL_ENV uv run --extra dev --extra tests pytest "$@"
