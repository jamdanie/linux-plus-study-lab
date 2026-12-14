#!/usr/bin/env bash
# Print only the new directory so the caller can save it in a variable.
set -eu
case ${1:-west} in
    west) approved=8; draft=12 ;;
    east) approved=19; draft=21 ;;
    *) echo "Choose west or east." >&2; exit 2 ;;
esac
lab=$(mktemp -d)
cd "$lab"
git init -q
git config user.name 'Practice Operator'
git config user.email 'operator@example.invalid'
git config commit.gpgSign false
printf 'port 7\n' > rack.txt
printf 'pending\n' > notes.txt
git add -- rack.txt notes.txt
git commit -qm 'Record baseline'
printf 'port %s\n' "$draft" > rack.txt
printf 'waiting for cable label\n' > notes.txt
git add -- rack.txt notes.txt
printf 'port %s\n' "$approved" > rack.txt
printf '%s\n' "$lab"
