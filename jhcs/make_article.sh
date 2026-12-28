#!/usr/bin/env bash
# usage: ./make_article.sh papers/<id>
# Build once to count pages, then rebuild with the right "pp. A–B"; prints the next paper's start page.
set -euo pipefail
cd "$(dirname "$0")"; P=${1%/}; ID=$(basename "$P")
A=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['start_page'])" "$P/config.json")
N=$(python3 tools/build.py "$P" --end-page $((A+9)) 2>/dev/null) || { python3 tools/build.py "$P"; exit 1; }
for _ in 1 2 3; do
  B=$((A+N-1)); M=$(python3 tools/build.py "$P" --end-page $B)
  [ "$M" = "$N" ] && break; N=$M
done
[ "$M" = "$N" ] || { echo "ERROR: page count does not settle" >&2; exit 1; }
echo "$ID: $N pages, pp. $A–$B. NEXT PAPER STARTS ON PAGE $((B+1))."
