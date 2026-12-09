#!/usr/bin/env bash
# Arguments: first feed, second feed, published report.
cat -- "$1" "$2" | LC_ALL=C sort -u > "$3"
