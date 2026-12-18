// Lexicon test (milestone M2). Checks lexicon/lexicon.json, the single source of Lojprob's word list:
// - it validates against lexicon/schema.json (a small built-in validator for the JSON Schema
//   keywords the schema uses; an unsupported keyword fails the test instead of being ignored);
// - entry ids are unique and don't collide with sentence ids;
// - every example id names a good sentence that uses the entry's form, every pitfall id names a
//   trap or bad sentence, in the files listed in sentence_sources (ids unique across them);
// - places run x1, x2, ... in order; an indicator (MAI) has none, a predicate (MOI) has some;
// - each anchor's odds and percent match its decibans, its la'a'o equivalent parses under Lojprob
//   (not standard camxes) with a number equal to its decibans, and the bands tile the scale.
// Usage: node tests/lexicon/lexicon.test.js [-v]
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..', '..');
const read = p => JSON.parse(fs.readFileSync(path.join(root, p), 'utf8'));
const verbose = process.argv.includes('-v');

// ---- minimal JSON Schema validator --------------------------------------------------------
const ANNOTATIONS = new Set(['$schema', '$id', 'title', 'description', '$comment', '$defs']);
const KEYWORDS = new Set(['type', 'properties', 'required', 'additionalProperties', 'items', 'enum',
  'const', 'pattern', 'minLength', 'minItems', 'uniqueItems', 'minimum', 'maximum', '$ref', 'oneOf', 'allOf']);
const typeOf = x => x === null ? 'null' : Array.isArray(x) ? 'array'
  : typeof x === 'number' ? (Number.isInteger(x) ? 'integer' : 'number') : typeof x;
const typeOk = (x, t) => typeOf(x) === t || (t === 'number' && typeOf(x) === 'integer');
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);

function unsupported(schema, at = '#') {
  if (typeof schema !== 'object' || schema === null) return [];
  let out = [];
  for (const [k, v] of Object.entries(schema)) {
    if (!KEYWORDS.has(k) && !ANNOTATIONS.has(k)) out.push(`${at}: unsupported keyword "${k}"`);
    if (k === 'properties' || k === '$defs') for (const [n, s] of Object.entries(v)) out = out.concat(unsupported(s, `${at}/${k}/${n}`));
    else if (k === 'items' || k === 'additionalProperties') out = out.concat(unsupported(v, `${at}/${k}`));
    else if (k === 'oneOf' || k === 'allOf') v.forEach((s, i) => { out = out.concat(unsupported(s, `${at}/${k}/${i}`)); });
  }
  return out;
}

function validate(x, schema, rootSchema, at = '$') {
  if (schema.$ref) {
    const target = schema.$ref.replace(/^#\//, '').split('/').reduce((s, k) => s && s[k], rootSchema);
    if (!target) return [`${at}: unresolved $ref ${schema.$ref}`];
    return validate(x, target, rootSchema, at);
  }
  const errs = [];
  if (schema.type) {
    const types = [].concat(schema.type);
    if (!types.some(t => typeOk(x, t))) return [`${at}: expected ${types.join(' or ')}, got ${typeOf(x)}`];
  }
  if ('const' in schema && !same(x, schema.const)) errs.push(`${at}: must be ${JSON.stringify(schema.const)}`);
  if (schema.enum && !schema.enum.some(e => same(e, x))) errs.push(`${at}: must be one of ${JSON.stringify(schema.enum)}`);
  if (typeof x === 'string') {
    if (schema.pattern && !new RegExp(schema.pattern, 'u').test(x)) errs.push(`${at}: "${x}" doesn't match ${schema.pattern}`);
    if (schema.minLength !== undefined && x.length < schema.minLength) errs.push(`${at}: shorter than ${schema.minLength}`);
  }
  if (typeof x === 'number') {
    if (schema.minimum !== undefined && x < schema.minimum) errs.push(`${at}: below ${schema.minimum}`);
    if (schema.maximum !== undefined && x > schema.maximum) errs.push(`${at}: above ${schema.maximum}`);
  }
  if (Array.isArray(x)) {
    if (schema.minItems !== undefined && x.length < schema.minItems) errs.push(`${at}: fewer than ${schema.minItems} items`);
    if (schema.uniqueItems && new Set(x.map(i => JSON.stringify(i))).size !== x.length) errs.push(`${at}: items not unique`);
    if (schema.items) x.forEach((item, i) => errs.push(...validate(item, schema.items, rootSchema, `${at}[${i}]`)));
  }
  if (typeOf(x) === 'object') {
    for (const k of schema.required || []) if (!(k in x)) errs.push(`${at}: missing "${k}"`);
    for (const [k, v] of Object.entries(x)) {
      if (schema.properties && k in schema.properties) errs.push(...validate(v, schema.properties[k], rootSchema, `${at}.${k}`));
      else if (schema.additionalProperties === false) errs.push(`${at}: unexpected field "${k}"`);
    }
  }
  for (const s of schema.allOf || []) errs.push(...validate(x, s, rootSchema, at));
  if (schema.oneOf) {
    const results = schema.oneOf.map(s => validate(x, s, rootSchema, at));
    const passing = results.filter(r => r.length === 0).length;
    if (passing !== 1) errs.push(passing ? `${at}: matches ${passing} oneOf branches`
      : results.reduce((a, b) => (b.length < a.length ? b : a)).join('\n     '));
  }
  return errs;
}

// ---- checks ---------------------------------------------------------------------------------
const schema = read('lexicon/schema.json'), lex = read('lexicon/lexicon.json');
const problems = [];
const fail = m => problems.push(m);

for (const u of unsupported(schema)) fail(`schema: ${u}`);

// The validator must catch what it claims to catch.
const good = lex.entries.find(e => e.kind === 'word');
const mustFail = {
  'missing required field': (() => { const e = { ...good }; delete e.definition; return e; })(),
  'unexpected field': { ...good, extra: 1 },
  'id not kebab-case': { ...good, id: 'La_a' },
  'unknown selmaho': { ...good, selmaho: 'UI' },
  'bad place number': { ...good, places: [{ place: 'x0', role: 'claim', description: 'd', if_empty: null }] },
  'no examples': { ...good, examples: [] },
};
for (const [what, entry] of Object.entries(mustFail))
  if (validate({ ...lex, entries: [entry] }, schema, schema).length === 0) fail(`validator self-test: ${what} was not caught`);

for (const e of validate(lex, schema, schema)) fail(`schema: ${e}`);

// Sentences named by examples and pitfalls.
const sentences = new Map();
for (const src of lex.sentence_sources || []) {
  if (!fs.existsSync(path.join(root, src))) { fail(`sentence source ${src} does not exist`); continue; }
  const data = read(src);
  for (const s of Array.isArray(data) ? data : data.sentences) {
    if (sentences.has(s.id)) fail(`sentence id ${s.id} appears twice across sentence_sources`);
    sentences.set(s.id, { ...s, src });
  }
}
const words = text => text.split(/\s+/).map(w => w.replace(/^\./, ''));

const ids = new Set();
for (const e of lex.entries || []) {
  const where = `${e.id} (${e.form})`;
  if (ids.has(e.id)) fail(`${where}: duplicate entry id`);
  ids.add(e.id);
  if (sentences.has(e.id)) fail(`${where}: entry id is also a sentence id in ${sentences.get(e.id).src}`);
  for (const x of e.examples || []) {
    const s = sentences.get(x);
    if (!s) fail(`${where}: example ${x} not found in ${lex.sentence_sources.join(', ')}`);
    else if (s.kind !== 'good') fail(`${where}: example ${x} is a ${s.kind} sentence, not good`);
    else if (!words(s.text).includes(e.form)) fail(`${where}: example ${x} doesn't use ${e.form}: ${s.text}`);
  }
  for (const x of e.pitfalls || []) {
    const s = sentences.get(x);
    if (!s) fail(`${where}: pitfall ${x} not found`);
    else if (s.kind !== 'trap' && s.kind !== 'bad') fail(`${where}: pitfall ${x} is a ${s.kind} sentence, not trap or bad`);
  }
  if (e.kind === 'word') {
    (e.places || []).forEach((p, i) => { if (p.place !== `x${i + 1}`) fail(`${where}: place ${i + 1} is ${p.place}`); });
    if (e.selmaho === 'MAI' && e.places.length) fail(`${where}: an indicator (MAI) has no places`);
    if (e.selmaho === 'MOI' && !e.places.length) fail(`${where}: a predicate (MOI) needs places`);
    if (e.form !== `${e.base.form}'o`) fail(`${where}: form should be its base ${e.base.form} + 'o`);
  }
  if (e.kind === 'convention') checkAnchor(e, where);
  if (verbose) console.log(`checked ${where}`);
}

function checkAnchor(e, where) {
  const a = e.anchor;
  if (!a) return;
  if (!e.form.startsWith(e.scale)) fail(`${where}: form doesn't start with its scale word ${e.scale}`);
  const b = a.band || {};
  if (a.comparison !== 'about') {
    if (a.odds !== null || a.probability_percent !== null || a.equivalent !== null) fail(`${where}: odds, percent and equivalent must be null unless comparison is about`);
    const want = a.comparison === 'above' ? { min: a.db, max: null } : { min: null, max: a.db };
    if (b.min !== want.min || b.max !== want.max) fail(`${where}: band of "${a.comparison} ${a.db}" should be ${JSON.stringify(want)}`);
    return;
  }
  if (!((b.min === null || b.min < a.db) && (b.max === null || a.db < b.max))) fail(`${where}: ${a.db} dB is outside its band`);
  for (const edge of [b.min, b.max]) if (edge !== null && Number.isInteger(edge)) fail(`${where}: band edge ${edge} is a whole number`);
  const odds = 10 ** (a.db / 10), pct = Math.round(100 * odds / (1 + odds));
  if (a.probability_percent !== pct) fail(`${where}: ${a.db} dB is ${pct}%, not ${a.probability_percent}%`);
  const m = /^(\d+) : (\d+)$/.exec(a.odds || '');
  if (!m) fail(`${where}: odds missing`);
  else if (Math.abs(10 * Math.log10(m[1] / m[2]) - a.db) > 0.05) fail(`${where}: odds ${a.odds} is not ${a.db} dB`);
  if (!a.equivalent) { fail(`${where}: equivalent missing`); return; }
  const n = decodeNumber(a.equivalent.replace(/ la'a'o$/, ''));
  if (n !== a.db) fail(`${where}: equivalent "${a.equivalent}" says ${n} dB, anchor says ${a.db}`);
  const sentence = `${a.equivalent} ba carvi`;
  const lp = parse('build/lojprob.js', sentence), std = parse('vendor/ilmentufa/camxes.js', sentence);
  if (lp === null) fail(`${where}: "${sentence}" doesn't parse under Lojprob`);
  else if (!/^\(\[\{PA:ji'i .*\} MAI:la'a'o\] \[BRIDI: /.test(lp)) fail(`${where}: "${sentence}" groups oddly: ${lp}`);
  if (std !== null) fail(`${where}: "${sentence}" parses under standard camxes`);
}

// The about-anchors of each scale must tile the line: sorted by decibans, each band ends where
// the next begins, and only the outermost bands are open-ended.
const scales = new Map();
for (const e of lex.entries || []) if (e.kind === 'convention' && e.anchor && e.anchor.comparison === 'about')
  scales.set(e.scale, [...(scales.get(e.scale) || []), e]);
for (const [scale, es] of scales) {
  es.sort((x, y) => x.anchor.db - y.anchor.db);
  es.forEach((e, i) => {
    const b = e.anchor.band || {};
    if ((i === 0) !== (b.min === null)) fail(`${scale} scale: ${e.form} band min should be ${i === 0 ? 'open' : 'closed'}`);
    if ((i === es.length - 1) !== (b.max === null)) fail(`${scale} scale: ${e.form} band max should be ${i === es.length - 1 ? 'open' : 'closed'}`);
    if (i > 0 && es[i - 1].anchor.band && es[i - 1].anchor.band.max !== b.min) fail(`${scale} scale: bands of ${es[i - 1].form} and ${e.form} don't meet`);
  });
}

function decodeNumber(pa) {
  const DIGITS = { no: 0, pa: 1, re: 2, ci: 3, vo: 4, mu: 5, xa: 6, ze: 7, bi: 8, so: 9 };
  let sign = 1, s = 0;
  for (const w of pa.split(' ').filter(w => w !== "ji'i")) {
    if (w === "ni'u") sign = -1;
    else if (w in DIGITS) s = 10 * s + DIGITS[w];
    else for (const d of w.match(/no|pa|re|ci|vo|mu|xa|ze|bi|so/g) || []) s = 10 * s + DIGITS[d];
  }
  return sign * s;
}

function parse(parser, text) {
  const pre = require(path.join(root, 'vendor/ilmentufa/camxes_preproc.js'));
  const post = require(path.join(root, 'vendor/ilmentufa/camxes_postproc.js'));
  try { return post.postprocessing(require(path.join(root, parser)).parse(pre.preprocessing(text)), 'CN'); }
  catch (_) { return null; }
}

// Single source: every word Lojprob adds to the grammar must have a lexicon entry, and the reverse.
// (tests/grammar/cases.test.js checks that the diff file is current.)
const spell = alts => alts.split(' / ').map(a => a.replace(/ /g, '').replace(/h/g, "'"));
const added = new Map();
const diffLines = fs.readFileSync(path.join(root, 'grammar/lojprob-vs-camxes.diff'), 'utf8').split('\n');
for (const line of diffLines.filter(l => l.startsWith('> '))) {
  const m = /^> (\w+) <- &cmavo \( (.*) \) &post_word$/.exec(line);
  if (!m) { fail(`grammar diff: can't read changed line: ${line}`); continue; }
  const old = diffLines.find(l => l.startsWith(`< ${m[1]} <- `));
  const before = old ? spell(/\( (.*) \)/.exec(old)[1]) : [];
  for (const w of spell(m[2])) if (!before.includes(w)) added.set(w, m[1]);
}
const lexWords = new Map((lex.entries || []).filter(e => e.kind === 'word').map(e => [e.form, e.selmaho]));
for (const [w, cls] of added)
  if (lexWords.get(w) !== cls) fail(`grammar adds ${w} to ${cls}, but the lexicon has ${lexWords.has(w) ? `it in ${lexWords.get(w)}` : 'no entry for it'}`);
for (const w of lexWords.keys()) if (!added.has(w)) fail(`lexicon word ${w} is not added by the grammar`);

for (const p of problems) console.log(`FAIL ${p}`);
const n = k => (lex.entries || []).filter(e => e.kind === k).length;
console.log(`lexicon: ${n('word')} words, ${n('convention')} conventions; ${problems.length} problem(s)`);
process.exit(problems.length ? 1 : 0);
