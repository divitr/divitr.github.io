#!/usr/bin/env bash
set -uo pipefail

FIGGLETON_REF=fcd06925380ad5a5894ece805c5fb980f7b22df8
FIG=(uvx --python 3.12 --from "git+https://github.com/divitr/figgleton@${FIGGLETON_REF}" fig)

status=0
for dir in research/tldr/figs/*/; do
  [ -f "${dir}project.figs" ] || continue
  if [ "$#" -gt 0 ] && [[ ! " $* " == *" $(basename "$dir") "* ]]; then
    continue
  fi
  echo "Building figures in ${dir}"
  (cd "$dir" && "${FIG[@]}" build . --media web) || status=1
  find "${dir}out" -type f ! -path "${dir}out/web/*.svg" -delete
  find "${dir}out/web" -type f -name "*_dark.svg" -delete
done
exit "$status"
