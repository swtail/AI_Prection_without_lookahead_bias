#!/usr/bin/env bash
# Nightly earnings run (scheduled 23:59 US/Eastern, Mon-Fri).
#
#   scripts/nightly.sh [YYYY-MM-DD]      (default: today in US/Eastern; before 06:00 ET, yesterday)
#
# 1. restores analysis state from the `analysis-state` branch
# 2. runs the pipeline for the date (exits quietly on NYSE holidays)
# 3. writes slim copies for Dropbox to ./upload/<date>/
# 4. commits state + full outputs back to `analysis-state` and pushes
#
# Prints a final line  RESULT <status> <date> <upload dir>  for the caller.
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO"

# Install into the same interpreter that runs the pipeline (plain `pip` may not be).
python3 -m pip install -q -r requirements-earnings.txt >/dev/null 2>&1 || \
  python3 -m pip install -q --break-system-packages -r requirements-earnings.txt >/dev/null 2>&1 || true

# Run date: today in US/Eastern; a run that starts before 06:00 ET (the 23:59 schedule
# spilling past midnight) analyzes the previous day.
if [ -n "${1:-}" ]; then
  DAY="$1"
else
  NOW="${NIGHTLY_NOW:-now}"   # NIGHTLY_NOW is for testing only
  HOUR=$(TZ=America/New_York date -d "$NOW" +%H)
  if [ "$((10#$HOUR))" -lt 6 ]; then DAY=$(TZ=America/New_York date -d "$NOW - 1 day" +%F)
  else DAY=$(TZ=America/New_York date -d "$NOW" +%F); fi
fi
WORK="${NIGHTLY_WORKDIR:-$REPO/.nightly}"
STATE_WT="$WORK/state-branch"
UPLOAD="$REPO/upload/$DAY"
echo "run date: $DAY"

# Trading-day check: exit 0 = trading day, 10 = holiday/weekend, anything else = error.
set +e
python3 -c "import sys; from earnings.calendar import is_trading_day; sys.exit(0 if is_trading_day('$DAY') else 10)"
rc=$?
set -e
if [ $rc -eq 10 ]; then echo "RESULT holiday $DAY -"; exit 0; fi
if [ $rc -ne 0 ]; then echo "RESULT error $DAY trading-day check failed (rc=$rc; missing packages?)"; exit 1; fi

: "${EARNINGS_USER_AGENT:?set EARNINGS_USER_AGENT (SEC requires a contact)}"

mkdir -p "$WORK"
git fetch -q origin analysis-state
rm -rf "$STATE_WT"
git worktree prune
git worktree add -q -B analysis-state "$STATE_WT" origin/analysis-state

export EARNINGS_AI_MODEL="${EARNINGS_AI_MODEL:-unknown}" EARNINGS_AI_EFFORT="${EARNINGS_AI_EFFORT:-unknown}"
if ! python3 -W ignore -m earnings.pipeline --date "$DAY" --universe "${EARNINGS_UNIVERSE:-all}" --out "$STATE_WT/outputs" --state "$STATE_WT/state"; then
  echo "RESULT error $DAY pipeline failed"
  exit 1
fi

if [ ! -f "$STATE_WT/outputs/$DAY/firm_summary.csv" ]; then
  echo "RESULT error $DAY no output written"
  exit 1
fi

rm -rf "$UPLOAD"
python3 -W ignore -m earnings.export "$STATE_WT/outputs/$DAY" "$UPLOAD"

cd "$STATE_WT"
git add -A
if ! git diff --cached --quiet; then
  git commit -q -m "State and outputs for run as of $DAY 23:59 ET (code $(git -C "$REPO" rev-parse --short HEAD))"
  for i in 1 2 3 4; do
    if git push -q origin analysis-state; then break; fi
    sleep $((2 ** i))
  done
fi

echo "RESULT ok $DAY $UPLOAD"
