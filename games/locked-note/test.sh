#!/usr/bin/env bash
set -eu
game="$(cd "$(dirname "$0")" && pwd)/ticket.sh"
round() (
    room=$(bash "$game" start "$1")
    cd "$room"
    trap 'chmod 700 rack && rm -f rack/note && rmdir rack && rmdir "$room"' EXIT
    expect() {
        status=0
        result=$(bash "$game" check) || status=$?
        [[ $status == "$1" && $result == *"$2"* && $result == *"$3/4" ]] || {
            echo "$result"; exit 1
        }
    }
    case "$1" in
        list)
            expect 1 'search rack' 1
            chmod u+rwx rack
            expect 1 'extra bits' 3
            chmod u-w rack ;;
        known)
            expect 1 'read directory' 2
            chmod 500 rack ;;
        double)
            expect 1 'search rack' 1
            chmod u+x rack
            expect 1 'note itself' 2
            chmod u+r rack/note ;;
    esac
    expect 0 'original message' 4
    chmod 700 rack
    rm rack/note
    printf 'wrong\n' >rack/note
    chmod 400 rack/note
    chmod 500 rack
    expect 1 'message changed' 3
    echo "$1 passed"
)
for name in list known double list; do round "$name"; done
