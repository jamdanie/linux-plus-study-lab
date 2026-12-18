#!/usr/bin/env bash
# Run as your normal Linux account. Only start writes files.
set -eu
if (( EUID == 0 )); then
    echo "Use a regular account. Root can bypass the failure you're testing." >&2
    exit 2
fi
note='Rack 6: replace the blue cable after lunch.'
case "${1:-}" in
    start)
        case "${2:-list}" in
            list) mode=400 ;;
            known) mode=100 ;;
            double) mode=400 ;;
            *) echo 'Pick list, known or double.' >&2; exit 2 ;;
        esac
        room=$(mktemp -d /tmp/locked-note.XXXXXXXX)
        cd "$room"
        mkdir rack
        chmod 700 rack
        printf '%s\n' "$note" > rack/note
        chmod 400 rack/note
        if [[ ${2:-} == double ]]; then chmod 000 rack/note; fi
        chmod "$mode" rack
        printf '%s\n' "$room"
        ;;
    check)
        if [[ ! -d rack || -L rack || ! -O rack ]]; then
            echo 'Run check inside your ticket folder with the original rack directory.' >&2
            exit 2
        fi
        score=0
        award() { score=$((score + 1)); echo "+1 $1"; }
        if ls -1U --color=never rack >/dev/null 2>&1; then
            award 'Can list names.'
        else
            echo 'Can the owner read directory entries?'
        fi
        if (cd rack) 2>/dev/null; then
            award 'Can enter rack.'
            if [[ -f rack/note && ! -L rack/note && -O rack/note ]]; then
                if printf '%s\n' "$note" | cmp -s - rack/note; then
                    award 'Read the original message.'
                elif [[ ! -r rack/note ]]; then
                    echo 'You reached the file. Check owner read on the note itself.'
                else
                    echo 'The message changed. Replay to recover the original.'
                fi
                if [[ $(stat -c %a rack) == 500 && $(stat -c %a rack/note) == 400 ]]; then
                    award 'Only the requested mode bits remain.'
                else
                    echo 'Check for missing or extra bits. Only the owner should list, enter and read. No writes.'
                fi
            else
                echo 'Expected a regular file you own at rack/note. Check the spelling or replay.'
            fi
        else
            echo 'Linux must search rack before it can check the note. Which directory bit allows that?'
        fi
        echo "$score/4"
        (( score == 4 ))
        ;;
    *) echo 'Usage: bash ticket.sh start [list|known|double] or bash ticket.sh check' >&2; exit 2 ;;
esac
