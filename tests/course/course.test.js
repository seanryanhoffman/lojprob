// Checks course/course.json against course/intro.md, the lexicon and the sentence sources (M6):
// - shape and ids: lessons and drills have unique kebab-case ids that no word or sentence uses;
// - lessons follow the "## " headings of intro.md in order, one section each;
// - teaches names lexicon ids, and every lexicon entry is taught somewhere;
// - a lesson's sentences are exactly the sentences tagged `text` [id] in its section of intro.md,
//   and fix drills point at trap sentences of that lesson;
// - each section's "### Drills" list has one line per drill;
// - every drill's answer is right: choices hold the answer, and a check recomputes it.
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..', '..');
const read = p => JSON.parse(fs.readFileSync(path.join(root, p), 'utf8'));

const problems = [];
const fail = m => problems.push(m);
const course = read('course/course.json');
const lex = read('lexicon/lexicon.json');
const intro = fs.readFileSync(path.join(root, 'course/intro.md'), 'utf8').split('\n');

const lexById = new Map(lex.entries.map(e => [e.id, e]));
const sentences = new Map();
for (const src of lex.sentence_sources) {
  const d = read(src);
  for (const s of Array.isArray(d) ? d : d.sentences) sentences.set(s.id, s);
}

if (course.format !== 'lojprob-course') fail('format must be lojprob-course');
if (!Number.isInteger(course.version)) fail('version must be an integer');

// Sections of intro.md under each "## " heading.
const sections = [];
for (const line of intro) {
  if (line.startsWith('## ')) sections.push({ heading: line.slice(3), lines: [] });
  else if (sections.length) sections[sections.length - 1].lines.push(line);
}
const headings = course.lessons.map(l => l.heading);
if (JSON.stringify(sections.map(s => s.heading)) !== JSON.stringify(headings))
  fail(`intro.md headings ${JSON.stringify(sections.map(s => s.heading))} do not match the lessons ${JSON.stringify(headings)}`);

// Answers that a check recomputes.
const db = (a, b) => 10 * Math.log10(a / b);
const bandOf = n => lex.entries.filter(e => e.kind === 'convention' && e.anchor.comparison === 'about')
  .find(e => (e.anchor.band.min === null || n > e.anchor.band.min) && (e.anchor.band.max === null || n < e.anchor.band.max));
function expected(d) {
  const c = d.check;
  if (!c) return undefined;
  if (c.update) return c.update.start + c.update.add.reduce((a, b) => a + b, 0) - c.update.subtract.reduce((a, b) => a + b, 0);
  if (c.db_of_odds) return db(...c.db_of_odds);
  if (c.percent_of_db !== undefined) return 100 / (1 + 10 ** (-c.percent_of_db / 10));
  if (c.anchor_of) return (lexById.get(c.anchor_of) || { anchor: {} }).anchor.db;
  if (c.band_of_db !== undefined) return (bandOf(c.band_of_db) || {}).form;
  if (c.odds_of_db !== undefined) return 10 ** (c.odds_of_db / 10);
  fail(`${d.id}: unknown check ${JSON.stringify(c)}`);
  return undefined;
}

const ids = new Set();
const taught = new Set();
const kebab = /^[a-z0-9]+(-[a-z0-9]+)*$/;
const claim = (id, where) => {
  if (!kebab.test(id || '')) fail(`${where}: id ${id} must be kebab-case`);
  if (ids.has(id)) fail(`${where}: id ${id} appears twice`);
  if (lexById.has(id) || sentences.has(id)) fail(`${where}: id ${id} is already a word or sentence id`);
  ids.add(id);
};
let drillCount = 0;
course.lessons.forEach((l, n) => {
  claim(l.id, l.id);
  for (const k of ['title', 'heading', 'teaches', 'sentences', 'drills']) if (!(k in l)) fail(`${l.id}: missing ${k}`);
  for (const t of l.teaches || []) {
    if (!lexById.has(t)) fail(`${l.id}: teaches ${t}, which is not in the lexicon`);
    taught.add(t);
  }
  for (const s of l.sentences || []) if (!sentences.has(s)) fail(`${l.id}: sentence ${s} is not in the sentence sources`);
  const sec = sections[n];
  if (!sec) return;
  const tagged = new Set();
  for (const line of sec.lines) for (const m of line.matchAll(/`[^`]+` \[([a-z0-9-]+)\]/g)) tagged.add(m[1]);
  const listed = new Set(l.sentences);
  for (const t of tagged) if (!listed.has(t)) fail(`${l.id}: intro.md tags [${t}] but the lesson does not list it`);
  for (const t of listed) if (!tagged.has(t)) fail(`${l.id}: lists ${t} but its intro.md section does not show it`);

  const start = sec.lines.indexOf('### Drills');
  if (start < 0) fail(`${l.id}: intro.md section has no "### Drills"`);
  else {
    const rest = sec.lines.slice(start + 1);
    const end = rest.findIndex(x => x.startsWith('#'));
    const items = (end < 0 ? rest : rest.slice(0, end)).filter(x => /^\d+\. /.test(x)).length;
    if (items !== l.drills.length) fail(`${l.id}: intro.md lists ${items} drills, course.json has ${l.drills.length}`);
  }

  for (const d of l.drills) {
    drillCount++;
    claim(d.id, `${l.id}/${d.id}`);
    const where = `${l.id}/${d.id}`;
    if (!d.prompt || !('answer' in d)) fail(`${where}: needs prompt and answer`);
    if (d.sentence && !listed.has(d.sentence)) fail(`${where}: sentence ${d.sentence} is not one of the lesson's sentences`);
    const want = expected(d);
    if (d.type === 'number') {
      if (typeof d.answer !== 'number' || typeof d.tolerance !== 'number') fail(`${where}: number drills need a numeric answer and tolerance`);
      if (!d.check) fail(`${where}: number drills need a check`);
      else if (!(Math.abs(want - d.answer) <= d.tolerance + 1e-9)) fail(`${where}: answer ${d.answer}, but the check gives ${want}`);
    } else if (d.type === 'choose') {
      if (!Array.isArray(d.choices) || !d.choices.includes(d.answer)) fail(`${where}: answer must be one of the choices`);
      if (new Set(d.choices).size !== (d.choices || []).length) fail(`${where}: choices repeat`);
      if (d.check && d.check.odds_of_db !== undefined) {
        const m = /^(\d+) to (\d+)$/.exec(d.answer);
        if (!m || Math.abs(m[1] / m[2] / want - 1) > 0.05) fail(`${where}: ${d.answer} is not within 5% of odds ${want.toFixed(3)}`);
        for (const c of d.choices) {
          const k = /^(\d+) to (\d+)$/.exec(c);
          if (c !== d.answer && k && Math.abs(k[1] / k[2] / want - 1) <= 0.05) fail(`${where}: wrong choice ${c} is also right`);
        }
      } else if (d.check && want !== d.answer) fail(`${where}: answer ${d.answer}, but the check gives ${want}`);
    } else if (d.type === 'fix') {
      const s = sentences.get(d.sentence);
      if (!s || s.kind !== 'trap') fail(`${where}: fix drills need a trap sentence`);
    } else fail(`${where}: unknown drill type ${d.type}`);
  }
});
for (const e of lex.entries) if (!taught.has(e.id)) fail(`lexicon entry ${e.id} is not taught by any lesson`);

// Self-test of the checks.
if (Math.abs(expected({ check: { db_of_odds: [10, 90] } }) + 9.54) > 0.01) fail('self-test: db_of_odds');
if (expected({ check: { band_of_db: 4 } }) !== "la'aru'e") fail('self-test: band_of_db');
if (Math.abs(expected({ check: { percent_of_db: -10 } }) - 9.09) > 0.01) fail('self-test: percent_of_db');

console.log(`course: ${course.lessons.length} lessons, ${drillCount} drills; ${problems.length} problem(s)`);
for (const p of problems) console.log('  ' + p);
process.exit(problems.length ? 1 : 0);
