#!/usr/bin/env bash
# Builds src/ from data/ and the latest InvenioRDM that pyproject.toml allows, with the settings in stubs.toml.
#
#     ./build.sh              # or ./build.sh --comments, to write where each type comes from into the stubs
#
# Also writes how the types were found to .temp/explanations.txt, and what ty says about the sources of Invenio with
# these stubs to .temp/invenio-errors/, in a file for each package that has errors. Each build empties .temp first.
#
# Updates .venv and uv.lock. In src/, only stubs that differ are written, and those of modules that are gone removed.
# A stub that was edited by hand stops the build: move the change to data/overrides and delete the file.
#
# The generator is cloned from GitHub. To use one that is not pushed yet, with its uncommitted changes:
#
#     RPTE_REPO=~/Projects/rpte ./build.sh
#
# Nothing is sent to the language model; its earlier answers in data/guesses.jsonl are used. Options are passed to
# rpte-stubs.
set -euo pipefail

# Both can be set as environment variables. A directory is used as it is, without the branch
RPTE_REPO=${RPTE_REPO:-git@github.com:oarepo/rust-python-types-extractor.git}
RPTE_BRANCH=${RPTE_BRANCH:-main}

rpte=.temp/rpte
if [[ -d $RPTE_REPO ]]; then rpte=$(cd "$RPTE_REPO" && pwd); fi # before the next cd, as it can be relative
cd "$(dirname "${BASH_SOURCE[0]}")"

rpte_stubs() {
    "$rpte/gen_stubs.sh" --offline "$@"
}

check_sources() {
    local stubs name path

    # A copy outside of site-packages: there, ty does not resolve relative imports such as "from .config import"
    mkdir .temp/sources .temp/invenio-errors
    for stubs in src/*-stubs; do
        name=$(basename "$stubs" -stubs)
        for path in .venv/lib/python*/site-packages/"$name"{,.py}; do
            if [[ -e $path ]]; then cp -R "$path" .temp/sources/; fi
        done
    done
    touch .temp/sources/ty.toml # else ty takes the rules for our stubs from pyproject.toml

    # .temp is in .gitignore, so ty would skip it. Migrations have no stubs
    (
        cd .temp/sources
        ../../.venv/bin/ty check --python ../../.venv --extra-search-path ../../src --output-format concise \
            --exit-zero --no-respect-ignore-files --exclude '**/alembic/**'
    ) | sed "s|$(pwd -P)/||g" | awk -F '[/:]' '/^[^ ]+:[0-9]+:[0-9]+: / {
        package = $1
        sub(/\.py$/, "", package)
        print >(".temp/invenio-errors/" package ".txt")
    }'
}

rm -f uv.lock # to get the latest versions
env -u VIRTUAL_ENV uv sync --quiet --extra dev --extra tests

rm -rf .temp
mkdir .temp
if [[ $rpte == .temp/rpte ]]; then
    git clone --quiet --depth 1 --branch "$RPTE_BRANCH" "$RPTE_REPO" "$rpte"
fi

rpte_stubs "$@"
rpte_stubs --explain '*' >.temp/explanations.txt 2>/dev/null # the first run has shown the messages
check_sources
