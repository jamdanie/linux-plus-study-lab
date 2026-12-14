#!/usr/bin/env bash
# Assess the index and working files without changing either.
set -eu
case ${1:-west} in
    west) approved=8 ;;
    east) approved=19 ;;
    *) echo "Choose west or east." >&2; exit 2 ;;
esac
if [[ ! -d .git ]] || ! git rev-parse --verify HEAD >/dev/null 2>&1; then
    echo "Run this from the temporary ticket repository." >&2
    exit 2
fi
score=0
point() {
    if "$@"; then
        score=$((score + 1))
        echo "PASS  $label"
    else
        echo "MISS  $hint"
    fi
}
staged_rack() {
    git show :rack.txt 2>/dev/null | cmp -s - <(printf 'port %s\n' "$approved")
}
only_rack() {
    [[ $(git diff --cached --name-status) == $'M\track.txt' ]]
}
files_intact() {
    [[ -f notes.txt && -f rack.txt ]] &&
        cmp -s notes.txt <(printf 'waiting for cable label\n') &&
        cmp -s rack.txt <(printf 'port %s\n' "$approved")
}
baseline() {
    [[ $(git rev-list --count HEAD) == 1 ]] &&
        git show HEAD:rack.txt | cmp -s - <(printf 'port 7\n') &&
        git show HEAD:notes.txt | cmp -s - <(printf 'pending\n')
}
label="Approved rack in the index"
hint="Compare git show :rack.txt with cat rack.txt. Stage the approved version."
point staged_rack
label="Only the rack edit is staged"
hint="Inspect git diff --cached --name-status. Remove extra paths from the index change."
point only_rack
label="Both working files preserved"
hint="Check the draft and the approved port on disk. Start a fresh ticket if you lost an edit."
point files_intact
label="Original baseline still checked out"
hint="Check git log --oneline. Stop before committing and replay if needed."
point baseline
echo "$score/4"
[[ $score == 4 ]]
