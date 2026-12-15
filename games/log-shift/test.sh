#!/usr/bin/env bash
set -eu
kit=$(cd "$(dirname "$0")" && pwd)
sandbox=$(mktemp -d)
trap 'rm -rf -- "$sandbox"' EXIT
export TMPDIR="$sandbox"
for rack in west east; do
    bash "$kit/start.sh" "$rack" <<'BASH'
set -eu
expect() {
    status=0
    output=$(python3 "$shift_kit/check.py") || status=$?
    if [[ ${output##*$'\n'} != "$1/4" || $status != "$2" ]]; then
        echo "$output" >&2
        exit 1
    fi
}
if [[ $shift_rack == west ]]; then
    [[ /proc/$$/fd/3 -ef app.log.1 ]]
else
    [[ /proc/$$/fd/3 -ef app.log ]]
fi
expect 2 1
printf '%s verified\n' "$shift_rack" >> app.log
expect 3 1
printf '%s ready\n' "$shift_rack" > app.log
exec 3>>app.log
expect 3 1
printf '%s verified\n' "$shift_rack" >&3
expect 4 0
expect 4 0
printf '%s verified\n' "$shift_rack" >&3
expect 3 1
exec 3>app.log
expect 1 1
echo "Passed $shift_rack"
BASH
done
