#!/bin/bash
# Builds the Lojprob parser from grammar/lojprob.peg into build/lojprob.js (git-ignored).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p build
cp grammar/lojprob.peg build/lojprob.peg
node vendor/ilmentufa/build-camxes.js build/lojprob.peg >/dev/null
test -s build/lojprob.js
