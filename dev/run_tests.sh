#!/bin/sh
# Runs the Garden's regression suites and reports PASS/FAIL for each, with a non-zero exit if any fails.
# A suite passes only if it exits 0 within its time limit AND its last "errors ..." line is exactly "errors []".
# Paths come from dev/tests/_env.py (override with GARDEN_REPO, GARDEN_SHOTS, GARDEN_CHROME).
# Needs: python3, playwright (pip); Chrome or Playwright's Chromium.
# Full logs: $GARDEN_LOGS (default /tmp/garden-test-logs)/<suite>.log
# Usage: sh dev/run_tests.sh            all suites
#        sh dev/run_tests.sh cardtest   only the named suites
cd "$(dirname "$0")/.." || exit 2
LOGS="${GARDEN_LOGS:-/tmp/garden-test-logs}"; mkdir -p "$LOGS"
SUITES="${*:-f2test f3test f4test f5test cardtest clicktest nowtest pintest f6test jtest resettest starkey searchtest myglossarytest nurserytest backtest encountertest artpasstest}"
COMMIT="$(git rev-parse --short HEAD 2>/dev/null || echo unknown)$( [ -n "$(git status --porcelain 2>/dev/null)" ] && echo '+dirty')"
pass=0; fail=0; failed=""
echo "Garden suites on $COMMIT"
for t in $SUITES; do
  timeout 420 python3 "dev/tests/$t.py" > "$LOGS/$t.log" 2>&1; code=$?
  last="$(grep -E '^errors' "$LOGS/$t.log" | tail -1)"
  if [ "$code" -eq 0 ] && [ "$last" = "errors []" ]; then
    printf "PASS  %-15s\n" "$t"; pass=$((pass+1))
  else
    why="exit $code"; [ "$code" -eq 124 ] && why="timed out"
    [ -n "$last" ] && why="$why; $(echo "$last" | cut -c1-200)"
    [ -z "$last" ] && why="$why; no errors line ($(tail -1 "$LOGS/$t.log" | cut -c1-120))"
    printf "FAIL  %-15s %s\n" "$t" "$why"; fail=$((fail+1)); failed="$failed $t"
  fi
done
echo "Summary on $COMMIT: $pass passed, $fail failed${failed:+ (}${failed# }${failed:+)}. Logs: $LOGS"
echo "Full glossary-box audit (slow, ~10 min, not run here): python3 dev/tests/glossaudit.py 8926 check"
[ "$fail" -eq 0 ]
