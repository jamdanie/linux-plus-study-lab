#!/usr/bin/env bash
set -eu
kit=$(cd "$(dirname "$0")" && pwd)
sandbox=$(mktemp -d)
trap 'rm -rf -- "$sandbox"' EXIT
export TMPDIR="$sandbox"
check_score() {
    status=0
    output=$(bash "$kit/check.sh" "$side") || status=$?
    [[ ${output##*$'\n'} == "$1/4" && $status == "$2" ]] || {
        echo "$output" >&2
        exit 1
    }
}
for side in west east; do
    (
        cd "$(bash "$kit/start.sh" "$side")"
        check_score 2 1
        git add rack.txt
        check_score 3 1
        git restore --staged notes.txt
        check_score 4 0
        git add notes.txt
        git reset -q HEAD -- notes.txt
        check_score 4 0
        printf 'pending\n' > notes.txt
        check_score 3 1
        echo "$side passed"
    )
done
