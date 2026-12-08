#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
lab=$(mktemp -d)
mkdir "$lab/reports"
cp approved.txt draft.txt "$lab/reports/"
chmod 600 "$lab/reports/approved.txt"
ln -s reports/retired.txt "$lab/current"
printf '%s\n' "$lab"
