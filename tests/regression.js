// Superset check: every CLL example that standard camxes parses must give a byte-identical
// parse tree under the Lojprob parser, and no CLL example may newly parse.
// Usage: node tests/regression.js
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const pre = require(path.join(root, 'vendor/ilmentufa/camxes_preproc.js'));
const std = require(path.join(root, 'vendor/ilmentufa/camxes.js'));
const lp = require(path.join(root, 'build/lojprob.js'));
const ex = JSON.parse(fs.readFileSync(path.join(__dirname, 'cll/cll_examples.json')));
// Pinned so a silent change to the corpus or the vendored parser is noticed.
const EXPECTED_TOTAL = 2155, EXPECTED_STD_PARSES = 1370;
let stdOk = 0, same = 0, differ = [], newly = [];
for (const e of ex) {
  let t = e.text; try { t = pre.preprocessing(t); } catch (_) {}
  let a = null, b = null;
  try { a = JSON.stringify(std.parse(t)); stdOk++; } catch (_) {}
  try { b = JSON.stringify(lp.parse(t)); } catch (_) {}
  if (a !== null) { if (a === b) same++; else differ.push(e.text); }
  else if (b !== null) newly.push(e.text);
}
console.log(`CLL examples: ${ex.length}; standard camxes parses ${stdOk}; identical under Lojprob ${same}; differ ${differ.length}; newly parse ${newly.length}`);
let bad = 0;
if (ex.length !== EXPECTED_TOTAL || stdOk !== EXPECTED_STD_PARSES) { console.log(`Corpus or vendored parser changed: expected ${EXPECTED_TOTAL}/${EXPECTED_STD_PARSES}. Update the pins only on purpose.`); bad = 1; }
if (differ.length) { console.log('Differ:', differ.slice(0, 10)); bad = 1; }
if (newly.length) { console.log('Newly parse:', newly.slice(0, 10)); bad = 1; }
process.exit(bad);
