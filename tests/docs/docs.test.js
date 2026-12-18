// Docs test (milestone M3). Lojban in the Markdown docs must be checked Lojban:
// - an example written as `sentence` [id] must name a sentence in the lexicon's sentence_sources
//   whose text is exactly that sentence (so the doc shows a parsed, tree-read sentence);
// - any other code span that parses under Lojprob as a whole sentence (it has a BRIDI and at least
//   three words) must be tagged with an id, so no untested sentence slips into the docs.
//   Fragments like `ni'u ci la'a'o` or `su'o ci cu'o'o` are fine untagged.
// Usage: node tests/docs/docs.test.js [-v]
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..', '..');
const read = p => JSON.parse(fs.readFileSync(path.join(root, p), 'utf8'));
const verbose = process.argv.includes('-v');
const DOCS = ['SPEC.md', 'semantics/RULES.md', 'course/intro.md', 'OPEN-QUESTIONS.md', 'README.md'];

const pre = require(path.join(root, 'vendor/ilmentufa/camxes_preproc.js'));
const post = require(path.join(root, 'vendor/ilmentufa/camxes_postproc.js'));
const lp = require(path.join(root, 'build/lojprob.js'));
const tree = t => { try { return post.postprocessing(lp.parse(pre.preprocessing(t)), 'CN'); } catch (_) { return null; } };

const sentences = new Map();
for (const src of read('lexicon/lexicon.json').sentence_sources)
  for (const s of [].concat(read(src).sentences || read(src))) sentences.set(s.id, s);

const problems = [];
let tagged = 0;
for (const doc of DOCS) {
  const file = path.join(root, doc);
  if (!fs.existsSync(file)) continue;
  const lines = fs.readFileSync(file, 'utf8').split('\n');
  lines.forEach((line, i) => {
    const at = `${doc}:${i + 1}`;
    const re = /`([^`]+)`( \[([a-z0-9-]+)\])?/g;
    let m;
    while ((m = re.exec(line))) {
      const [, text, , id] = m;
      if (id) {
        tagged++;
        const s = sentences.get(id);
        if (!s) problems.push(`${at}: [${id}] is not a sentence id`);
        else if (s.text !== text) problems.push(`${at}: [${id}] has text "${s.text}", doc says "${text}"`);
        else if (verbose) console.log(`ok ${at} [${id}]`);
      } else if (/^[a-z'., ]+$/.test(text) && text.trim().split(/\s+/).length >= 3) {
        const t = tree(text);
        if (t && t.includes('BRIDI')) problems.push(`${at}: untagged sentence \`${text}\`: add it to a sentence file and tag it [id]`);
      }
    }
  });
}
for (const p of problems) console.log(`FAIL ${p}`);
console.log(`docs: ${tagged} tagged example(s); ${problems.length} problem(s)`);
process.exit(problems.length ? 1 : 0);
