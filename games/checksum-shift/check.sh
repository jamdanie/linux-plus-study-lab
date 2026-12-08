#!/usr/bin/env bash
set -eu
cd "${1:?Supply the lab directory}"
score=0
if sha256sum -c --status original.sha256; then
  echo "Originals preserved"
  score=$((score + 1))
else
  echo "Check the three inbox files."
fi
if [[ -f restored/report.txt && ! -L restored/report.txt ]]; then
  echo "Report staged"
  score=$((score + 1))
else
  echo "Copy the selected file to restored/report.txt."
fi
if (cd restored && sha256sum -c --status ../trusted.sha256); then
  echo "Approved bytes match"
  score=$((score + 1))
else
  echo "Compare the entire digest, including the effect of a final newline."
fi
echo "Score: $score/3"
