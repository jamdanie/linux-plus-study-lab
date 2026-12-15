#!/usr/bin/env bash
# Run as a child shell so the open writer belongs only to this session.
set -eu
case ${1:-west} in
    west|east) shift_rack=${1:-west} ;;
    *) echo "Choose west or east." >&2; exit 2 ;;
esac
export shift_rack
shift_kit=$(cd "$(dirname "$0")" && pwd)
export shift_kit
work=$(mktemp -d)
cd "$work"
printf '%s start\n' "$shift_rack" > app.log
exec 3>>app.log
mv app.log app.log.1
printf '%s ready\n' "$shift_rack" > app.log
printf '%s late\n' "$shift_rack" >&3
if [[ $shift_rack == east ]]; then
    # The east collector reopened the right path with the wrong access mode.
    exec 3<app.log
fi
printf 'Temporary %s ticket in %s\n' "$shift_rack" "$PWD"
printf 'Type exit to leave this practice shell.\n'
exec bash --noprofile --norc
