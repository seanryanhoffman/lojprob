// Parses every proposal example with the parser it needs. "std" examples must parse under
// standard camxes AND give the same tree under Lojprob; "proto" examples must parse under
// Lojprob and must NOT parse under standard camxes (they use new words).
// If an example has "expect_tree", the CN-mode tree must match it exactly, so a sentence that
// parses but groups its words wrongly fails. Usage: node tests/prototype/examples.test.js [-v]
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..', '..');
const v = p => require(path.join(root, p));
const pre = v('vendor/ilmentufa/camxes_preproc.js'), post = v('vendor/ilmentufa/camxes_postproc.js');
const std = v('vendor/ilmentufa/camxes.js'), lp = v('build/lojprob.js');
const ex = JSON.parse(fs.readFileSync(path.join(__dirname, 'proposal_examples.json')));
const verbose = process.argv.includes('-v');
let bad = 0;
for (const e of ex) {
  const t = pre.preprocessing(e.text);
  let s = null, p = null;
  try { s = std.parse(t); } catch (_) {}
  try { p = lp.parse(t); } catch (_) {}
  let ok = e.needs === 'std' ? (s !== null && p !== null && JSON.stringify(s) === JSON.stringify(p))
                             : (p !== null && s === null);
  const tree = p !== null ? post.postprocessing(p, 'CN') : 'NO PARSE';
  if (ok && e.expect_tree && tree !== e.expect_tree) ok = false;
  if (!ok) bad++;
  if (!ok || verbose) console.log(`${ok ? 'PASS' : 'FAIL'} ${e.id} [${e.needs}]: ${e.text}\n     ${tree}`);
}
console.log(`${ex.length - bad}/${ex.length} proposal examples pass`);
process.exit(bad ? 1 : 0);
