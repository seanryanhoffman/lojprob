// Grammar test corpus for Lojprob's new words (milestone M1).
// good: must parse under Lojprob and match expect_tree; if it uses a new word, standard camxes
//       must reject it, otherwise standard camxes must give the identical tree.
// bad:  must not parse under Lojprob.
// trap: parses, but groups words in a way the speaker probably didn't mean; expect_tree pins
//       that wrong grouping and "note" names the fix.
// Also checks: every new word has good and bad cases, every old placeholder has a bad case,
// grammar/lojprob-vs-camxes.diff is current, and each new word sits in its selma'o rule.
// Usage: node tests/grammar/cases.test.js [-v]
const fs = require('fs'), path = require('path'), { spawnSync } = require('child_process');
const root = path.join(__dirname, '..', '..');
const v = p => require(path.join(root, p));
const pre = v('vendor/ilmentufa/camxes_preproc.js'), post = v('vendor/ilmentufa/camxes_postproc.js');
const std = v('vendor/ilmentufa/camxes.js'), lp = v('build/lojprob.js');
const cases = JSON.parse(fs.readFileSync(path.join(__dirname, 'cases.json')));
const words = JSON.parse(fs.readFileSync(path.join(root, 'lexicon/lexicon.json'))).entries.filter(e => e.kind === 'word');
const verbose = process.argv.includes('-v');
const problems = [];
const tryParse = (parser, text) => { try { return parser.parse(pre.preprocessing(text)); } catch (_) { return null; } };
const uses = (text, w) => text.split(/\s+/).includes(w);

const ids = new Set();
for (const c of cases) {
  const where = `${c.id} [${c.kind}]: ${c.text}`;
  if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(c.id)) problems.push(`${where}\n     id is not kebab-case`);
  if (ids.has(c.id)) problems.push(`${where}\n     duplicate id`);
  ids.add(c.id);
  const p = tryParse(lp, c.text), s = tryParse(std, c.text);
  const sameAsStd = s !== null && p !== null && JSON.stringify(s) === JSON.stringify(p);  // before postprocessing, which mutates the tree
  const tree = p !== null ? post.postprocessing(p, 'CN') : 'NO PARSE';
  let why = null;
  if (c.kind === 'bad') {
    if (p !== null) why = 'should not parse';
  } else if (c.kind === 'good' || c.kind === 'trap') {
    if (p === null) why = 'does not parse';
    else if (tree !== c.expect_tree) why = `tree differs from expect_tree:\n     want ${c.expect_tree}`;
    else if (words.some(w => uses(c.text, w.form))) { if (s !== null) why = 'uses a new word but standard camxes parses it'; }
    else if (!sameAsStd) why = 'plain Lojban but standard camxes rejects it or gives a different tree';
    if (c.kind === 'trap' && !c.note) why = 'trap without a note naming the fix';
    if (!c.gloss || !c.english) why = why || 'missing gloss or english';
  } else why = `unknown kind "${c.kind}"`;
  if (why) problems.push(`${where}\n     ${why}\n     got  ${tree}`);
  else if (verbose) console.log(`PASS ${where}\n     ${tree}`);
}

for (const w of words) {
  for (const kind of ['good', 'bad'])
    if (!cases.some(c => c.kind === kind && uses(c.text, w.form))) problems.push(`no ${kind} case uses ${w.form}`);
  if (!cases.some(c => c.kind === 'bad' && uses(c.text, w.placeholder))) problems.push(`no bad case for old placeholder ${w.placeholder}`);
}

const peg = fs.readFileSync(path.join(root, 'grammar/lojprob.peg'), 'utf8');
for (const w of words) {
  const spelled = w.form.replace(/'/g, 'h').split('').join(' ');
  const rule = peg.split('\n').find(l => l.startsWith(`${w.selmaho} <- `)) || '';
  if (!rule.includes(spelled)) problems.push(`${w.form} is not in the ${w.selmaho} rule of grammar/lojprob.peg`);
}
const d = spawnSync('diff', [path.join(root, 'vendor/ilmentufa/camxes.peg'), path.join(root, 'grammar/lojprob.peg')], { encoding: 'utf8' });
if (d.stdout !== fs.readFileSync(path.join(root, 'grammar/lojprob-vs-camxes.diff'), 'utf8'))
  problems.push('grammar/lojprob-vs-camxes.diff is out of date: regenerate it with diff vendor/ilmentufa/camxes.peg grammar/lojprob.peg');

for (const p of problems) console.log(`FAIL ${p}`);
const counts = ['good', 'bad', 'trap'].map(k => `${cases.filter(c => c.kind === k).length} ${k}`).join(', ');
console.log(`grammar cases: ${counts}; ${problems.length} problem(s)`);
process.exit(problems.length ? 1 : 0);
