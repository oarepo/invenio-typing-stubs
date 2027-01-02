#!/usr/bin/env bash
# Checks the stubs, and code that uses them. Needs uv. The first run installs InvenioRDM into .venv.
#
# The shared workflows of oarepo/oarepo expect the run.sh of a library that runs on OARepo. This one only answers the
# commands they call. It does not use oarepo-cli: that would install OARepo's patched Invenio, and the stubs are for
# the original one.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

# The workflows set these to the index with the patched Invenio
unset VIRTUAL_ENV UV_EXTRA_INDEX_URL PIP_EXTRA_INDEX_URL

if [[ ${1:-} == --no-editable ]]; then shift; fi # no difference here, the tests read the stubs from src
case ${1:-} in
    oarepo-versions) # the test matrix. Every list needs an entry, but only the version of Python is used
        echo '{"oarepo_versions": ["15"], "python_versions": ["3.14"], "node_versions": ["24"]}'
        exit ;;
    venv) exec uv sync --python "${PYTHON_VERSION:-3.14}" --extra dev --extra tests ;;
    start | stop) exit ;; # ty needs no services
    test) shift ;;
esac
if [[ ${1:-} == --with-coverage ]]; then shift; fi # there is no code to cover
uv run --extra dev --extra tests pytest "$@"
