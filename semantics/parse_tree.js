// Parses Lojprob texts and prints their trees as JSON, for the Python translator.
// Input on stdin: a JSON list of texts. Output: a JSON list, one entry per text: the parse tree in
// camxes "JCN" mode (the same tree as expect_tree in the test files, as nested JSON lists), or
// null if the text doesn't parse. Needs build/lojprob.js (bash scripts/build-parser.sh).
const path = require('path'), fs = require('fs');
const root = path.join(__dirname, '..');
const pre = require(path.join(root, 'vendor/ilmentufa/camxes_preproc.js'));
const post = require(path.join(root, 'vendor/ilmentufa/camxes_postproc.js'));
const lp = require(path.join(root, 'build/lojprob.js'));
const texts = JSON.parse(fs.readFileSync(0, 'utf8'));
const out = texts.map(t => {
  try { return JSON.parse(post.postprocessing(lp.parse(pre.preprocessing(t)), 'JCN')); }
  catch (_) { return null; }
});
process.stdout.write(JSON.stringify(out));
