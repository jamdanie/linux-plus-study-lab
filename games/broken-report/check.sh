#!/usr/bin/env bash
set -eu
base=$(dirname "$0")
lab=${1:?Pass the directory printed by start.sh}
score=0
check() {
  local hint=$1
  shift
  if "$@"; then
    score=$((score + 1))
    echo "Pass"
  else
    echo "Hint: $hint"
  fi
}
check "Inspect the relative destination with readlink." test "$(readlink "$lab/current" || true)" = reports/approved.txt
check "Check the approved file mode with stat." test "$(stat -c %a "$lab/reports/approved.txt" 2>/dev/null || true)" = 640
check "Read the report through current and compare it with the original." cmp -s "$lab/current" "$base/approved.txt"
check "Keep the original draft intact." cmp -s "$lab/reports/draft.txt" "$base/draft.txt"
echo "Score: $score/4"
