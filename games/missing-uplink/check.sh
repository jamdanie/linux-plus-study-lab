#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
port=$(awk -F, '$1=="R07" && $3=="active" {print $2}' ports.csv)
time=$(awk '$2=="R07" && $3=="report" && $4=="received" {print $1}' events.log)
if [[ -z "$port" || -z "$time" ]]; then
  echo "Missing active port or receipt. Check the evidence files."
  exit 1
fi
score=0
ask() {
  local prompt=$1 expected=$2 hint=$3 answer
  read -r -p "$prompt " answer
  if [[ "$answer" == "$expected" ]]; then
    echo "Correct"
    score=$((score + 1))
  else
    echo "Hint: $hint"
  fi
}
ask "Active R07 port?" "$port" "Match the rack and state in ports.csv."
ask "Report receipt time?" "$time" "Look past link up in events.log."
ask "Ticket code?" "R07-$port-$time" "List hidden entries inside handoff."
echo "Score: $score/3"
