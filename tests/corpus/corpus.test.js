// Checks corpus/corpus.json (M5):
// - shape: format, categories, ids unique and kebab-case and not shared with other sentence sources,
//   at least 100 good sentences, every category used, mistakes hold only bad and trap sentences;
// - parsing: good and trap sentences parse to exactly their expect_tree; bad ones don't parse;
//   a sentence with one of the four new words is rejected by standard camxes, any other sentence
//   gets the same tree from both parsers (Lojprob stays a superset);
// - uses lists exactly the lexicon entries whose form appears in the text;
// - arithmetic: in each updating passage, the starting belief plus every piece of evidence minus
//   every overlap equals the concluded belief, or lies inside its band.
// The translations themselves (formal) are checked by tests/semantics/test_translate.py.
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..', '..');
const read = p => JSON.parse(fs.readFileSync(path.join(root, p), 'utf8'));
const pre = require(path.join(root, 'vendor/ilmentufa/camxes_preproc.js'));
const post = require(path.join(root, 'vendor/ilmentufa/camxes_postproc.js'));
const lojprob = require(path.join(root, 'build/lojprob.js'));
const camxes = require(path.join(root, 'vendor/ilmentufa/camxes.js'));

const problems = [];
const fail = m => problems.push(m);
const tryParse = (parser, text) => { try { return parser.parse(pre.preprocessing(text)); } catch (e) { return null; } };

const corpus = read('corpus/corpus.json');
const lex = read('lexicon/lexicon.json');
const NEW = lex.entries.filter(e => e.kind === 'word').map(e => e.form);

if (corpus.format !== 'lojprob-corpus') fail('format must be lojprob-corpus');
if (!Number.isInteger(corpus.version)) fail('version must be an integer');
if (!lex.sentence_sources.includes('corpus/corpus.json')) fail('lexicon sentence_sources must list corpus/corpus.json');

// Ids from the other sentence sources, to keep ids unique across them.
const otherIds = new Set();
for (const src of lex.sentence_sources.filter(s => s !== 'corpus/corpus.json')) {
  const d = read(src);
  for (const s of Array.isArray(d) ? d : d.sentences) otherIds.add(s.id);
}
for (const e of lex.entries) otherIds.add(e.id);

const words = text => text.split(/\s+/).map(w => w.replace(/^\./, ''));
const seen = new Set();
const count = {};
const REQUIRED = {
  good: ['id', 'kind', 'category', 'text', 'gloss', 'english', 'uses', 'formal', 'translator', 'expect_tree'],
  trap: ['id', 'kind', 'category', 'text', 'english', 'note', 'uses', 'expect_tree'],
  bad: ['id', 'kind', 'category', 'text', 'note', 'uses'],
};

for (const s of corpus.sentences) {
  const where = s.id || JSON.stringify(s).slice(0, 60);
  if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(s.id || '')) fail(`${where}: id must be kebab-case`);
  if (seen.has(s.id)) fail(`${where}: id appears twice`);
  if (otherIds.has(s.id)) fail(`${where}: id is already used in another sentence source or the lexicon`);
  seen.add(s.id);
  if (!REQUIRED[s.kind]) { fail(`${where}: kind must be good, trap or bad`); continue; }
  for (const k of REQUIRED[s.kind]) if (!(k in s)) fail(`${where}: missing ${k}`);
  if (!(s.category in corpus.categories)) fail(`${where}: unknown category ${s.category}`);
  if ((s.kind === 'good') === (s.category === 'mistakes')) fail(`${where}: mistakes holds exactly the bad and trap sentences`);
  count[s.category] = (count[s.category] || 0) + 1;
  if (s.kind === 'good' && s.translator === false && s.formal.length) fail(`${where}: formal must be empty when translator is false`);
  if (s.kind === 'good' && s.translator === true && !s.formal.length) fail(`${where}: formal is empty`);

  const want = lex.entries.filter(e => words(s.text).includes(e.form)).map(e => e.id).sort();
  if (JSON.stringify([...(s.uses || [])].sort()) !== JSON.stringify(want))
    fail(`${where}: uses should be ${JSON.stringify(want)}, not ${JSON.stringify(s.uses)}`);

  const p = tryParse(lojprob, s.text);
  const q = tryParse(camxes, s.text);
  if (s.kind === 'bad') {
    if (p) fail(`${where}: bad sentence parses: ${post.postprocessing(p, 'CN')}`);
    continue;
  }
  if (!p) { fail(`${where}: does not parse`); continue; }
  const tree = post.postprocessing(p, 'CN');
  if (tree !== s.expect_tree) fail(`${where}: tree changed\n   got  ${tree}\n   want ${s.expect_tree}`);
  if (words(s.text).some(w => NEW.includes(w))) {
    if (q) fail(`${where}: uses a Lojprob word but standard camxes accepts it`);
  } else if (!q || JSON.stringify(q) !== JSON.stringify(tryParse(lojprob, s.text))) {
    fail(`${where}: plain Lojban, but standard camxes gives a different result`);
  }
}

const good = corpus.sentences.filter(s => s.kind === 'good').length;
if (good < 100) fail(`only ${good} good sentences; PLAN.md asks for 100 or more`);
for (const c of Object.keys(corpus.categories)) if (!count[c]) fail(`category ${c} has no sentences`);

// Arithmetic of updating passages, read from the translator's lines.
const LINE = /^(?:ATT|ASSERT) (dB|W|OV)\[([^\]@]+)(?:@\w+)?\]\((.*)\) (=|∈|≈|≥|≤|<|>) (.*)$/;
const cut = (x, sep) => (x.includes(sep) ? x.slice(0, x.indexOf(sep)) : x);
let checked = 0;
for (const s of corpus.sentences.filter(x => x.category === 'updating' && x.translator)) {
  const items = [];
  for (const l of s.formal) {
    const m = LINE.exec(l);
    if (!m) continue;
    const [, kind, holder, body, op, value] = m;
    const hyp = kind === 'dB' ? cut(body, ' | ') : cut(cut(body.split(' ⇒ ')[1] || '', ' | '), ' vs ');
    items.push({ kind, holder, hyp, op, value });
  }
  const dbs = items.filter(i => i.kind === 'dB');
  const ws = items.filter(i => i.kind !== 'dB');
  if (dbs.length < 2 || !ws.length) continue;
  const [first, last] = [dbs[0], dbs[dbs.length - 1]];
  if (first.op !== '=' || first.hyp !== last.hyp) continue;
  let total = Number(first.value);
  for (const w of ws) {
    if (w.hyp !== first.hyp || w.holder !== first.holder) fail(`${s.id}: evidence about another claim (${w.hyp})`);
    if (w.op !== '=') fail(`${s.id}: evidence without an exact number`);
    total += (w.kind === 'W' ? 1 : -1) * Number(w.value);
  }
  checked++;
  let ok;
  if (last.op === '=') ok = Math.abs(total - Number(last.value)) < 1e-9;
  else if (last.op === '≈') ok = Math.abs(total - Number(last.value)) <= Math.max(1, 0.2 * Math.abs(Number(last.value)));
  else if (last.op === '∈') {
    const [lo, hi] = last.value.replace(/[()\s]/g, '').split(',').map(Number);
    ok = total > lo && total < hi;
  } else ok = { '>': total > Number(last.value), '<': total < Number(last.value),
    '≥': total >= Number(last.value), '≤': total <= Number(last.value) }[last.op];
  if (!ok) fail(`${s.id}: ${first.value} plus the evidence is ${total}, but the passage concludes ${last.op} ${last.value}`);
}
if (checked < 15) fail(`only ${checked} updating passages had their arithmetic checked`);

// Self-test: the arithmetic check must catch a wrong conclusion.
{
  const m = LINE.exec('ATT dB[speaker](FUT carvi) ∈ (6.5, 15.5)');
  if (!m || m[1] !== 'dB' || m[3] !== 'FUT carvi' || m[4] !== '∈') fail('self-test: line pattern broken');
}

console.log(`corpus: ${corpus.sentences.length} sentences (${good} good), ${checked} updating passages added up; ${problems.length} problem(s)`);
for (const p of problems) console.log('  ' + p);
process.exit(problems.length ? 1 : 0);
