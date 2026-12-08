#!/usr/bin/env bash
set -eu
lab=$(mktemp -d)
cd "$lab"
mkdir inbox restored
printf 'R07 uplink 17\nstatus verified\n' > report.txt
sha256sum report.txt > trusted.sha256
mv report.txt inbox/b.txt
printf 'R07 uplink 71\nstatus verified\n' > inbox/a.txt
printf 'R07 uplink 17\nstatus verified' > inbox/c.txt
sha256sum inbox/*.txt > original.sha256
printf '%s\n' "$lab"
