#!/bin/bash
# The whole check: the Stop hook runs it at the end of cloud sessions and CI runs it on every
# push and PR. Needs node (and python3 once Python tests exist). This file is locked for Claude,
# so new tests are picked up automatically: any tests/**/*.test.js runs with node and any
# tests/**/test_*.py runs with python3; each must exit 0.
set -uo pipefail
cd "$(dirname "$0")/.."
fail=0

if [ ! -d node_modules/pegjs ]; then
  echo "==> installing node dependencies"
  npm ci --silent || { echo "npm ci failed"; exit 1; }
fi

echo "==> every JSON file parses"
for f in $(git ls-files '*.json'); do
  node -e "JSON.parse(require('fs').readFileSync(process.argv[1],'utf8'))" "$f" || { echo "bad JSON: $f"; fail=1; }
done

echo "==> build the Lojprob parser"
bash scripts/build-parser.sh || { echo "parser build failed"; exit 1; }

echo "==> superset: CLL examples parse identically under Lojprob and standard camxes"
node tests/regression.js || fail=1

echo "==> JavaScript tests (tests/**/*.test.js)"
while IFS= read -r t; do
  echo "--- $t"; node "$t" || fail=1
done < <(find tests -name '*.test.js' | sort)

echo "==> Python tests (tests/**/test_*.py)"
while IFS= read -r t; do
  echo "--- $t"; python3 "$t" || fail=1
done < <(find tests -name 'test_*.py' | sort)

echo "==> plan files exist"
for f in BRIEF.md PROPOSAL.md PLAN.md PROGRESS.md CLAUDE.md; do [ -f "$f" ] || { echo "missing $f"; fail=1; }; done

[ "$fail" -eq 0 ] && echo "All checks passed." || echo "Some checks failed."
exit "$fail"
