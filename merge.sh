#!/usr/bin/env bash
# Merges the recordings in data/rpte-types and data/test-types, each into its merged.jsonl.
#
# Copy new .jsonl files into these directories and run this. It removes them once they are merged. Each line is kept
# once. The lines are sorted by kind, module and name, so that git only shows what is new.
#
# Stop the recorded programs first: what they write into a file after it was merged would be lost.
set -eu
export LC_ALL=C # the same order on every computer
cd "$(dirname "$0")/data"

# The end of a file without a line break was cut off when the program was killed
lines() {
    for file; do
        if [ -n "$(tail -c 1 "$file")" ]; then sed '$d' "$file"; else cat "$file"; fi
    done
}

for directory in rpte-types test-types; do
    files=("$directory"/*.jsonl)
    [ -e "${files[0]}" ] || { echo "$directory: no .jsonl files" >&2; exit 1; }
    merged=$directory/merged.jsonl
    lines "${files[@]}" >"$directory/all.tmp"
    sort -u -o "$directory/merged.tmp" "$directory/all.tmp"
    mv "$directory/merged.tmp" "$merged"
    rm "$directory/all.tmp"
    for file in "${files[@]}"; do
        [ "$file" = "$merged" ] || rm "$file"
    done
    echo "$merged: $(($(wc -l <"$merged"))) lines from ${#files[@]} files"
done
