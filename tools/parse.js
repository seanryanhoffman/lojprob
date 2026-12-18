#!/usr/bin/env node
// Print the Lojprob parse tree (CN bracket form, as recorded in expect_tree) for each text given
// as an argument, and say whether standard camxes accepts it and gives the same tree.
//   node tools/parse.js "ci la'a'o ba carvi"
const r = require('path').join(__dirname, '..') + '/';
const pre = require(r + 'vendor/ilmentufa/camxes_preproc.js');
const post = require(r + 'vendor/ilmentufa/camxes_postproc.js');
const lp = require(r + 'build/lojprob.js');
const std = require(r + 'vendor/ilmentufa/camxes.js');
const texts = process.argv.slice(2);
if (!texts.length) { console.error('usage: node tools/parse.js TEXT [TEXT...]'); process.exit(2); }
let bad = 0;
for (const t of texts) {
  let p = null, s = null, err = '';
  try { p = lp.parse(pre.preprocessing(t)); } catch (e) { err = e.message; }
  try { s = std.parse(pre.preprocessing(t)); } catch (e) {}
  console.log(t);
  if (!p) { console.log('  does not parse: ' + err); bad = 1; continue; }
  const same = s && JSON.stringify(p) === JSON.stringify(s);
  console.log('  ' + post.postprocessing(p, 'CN'));
  console.log('  standard camxes: ' + (!s ? 'rejects (uses a Lojprob word)' : same ? 'same tree' : 'DIFFERENT tree'));
}
process.exit(bad);
