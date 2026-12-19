# Lojprob

A probabilistic branch of Lojban: degrees of belief, evidence and updating, precise enough to speak aloud and think in. Every valid Lojban sentence stays valid and keeps its meaning.

- BRIEF.md: what Sean wants and why.
- PROPOSAL.md: the approved design (approach, new words, examples, risks).
- PLAN.md / PROGRESS.md: the milestones and where they stand. OPEN-QUESTIONS.md: what is still open, weak spots, next steps.
- docs/research-notes.md: verified facts, sources and known traps.
- grammar/lojprob.peg: the grammar (camxes.peg plus two changed lines); tests/grammar/cases.json: grammatical, ungrammatical and trap sentences.
- lexicon/lexicon.json: every new word and `la'a` scale anchor, with definitions, places, formal meaning and example sentence ids, in a course-importable shape (lexicon/schema.json). The single source of the word list.
- SPEC.md: what the words mean and how they combine with the rest of Lojban; semantics/RULES.md and semantics/translate.py: the translation into probability logic.
- corpus/corpus.json: 125 example sentences (everyday, reasoning, updating, mistakes), each with a gloss, English, formal meaning and parse tree.
- course/intro.md: a six-lesson introduction with drills for someone who knows basic Lojban; course/course.json: the same lessons and drills with ids, for a learning app.

Check everything: `bash scripts/check.sh` (needs Node.js and Python 3).

Parse a sentence: `bash scripts/build-parser.sh` once, then `node tools/parse.js "ci la'a'o ba carvi"` prints the tree and whether standard Lojban agrees. Translate one: `python3 semantics/translate.py "ci la'a'o ba carvi"`.

Check a sentence for traps (parses, but probably not as meant): `python3 tools/lint.py "la .bob. ba klama ci la'a'o"`.

Check a word: `python3 tools/check_words.py` checks the Lojprob words in the lexicon against a dictionary snapshot; add `--live` to ask the live dictionary, or pass candidates with `--slot MOI`. `python3 tools/dictionary_entries.py` prints the four words as dictionary entries ready to paste.

The four new words: `la'a'o` (I give this n decibans), `cu'o'o` (has log-odds n dB), `ja'o'o` (is n dB of evidence), `ku'a'o` (two clues overlap by n dB). Each is an existing Lojban word plus `'o`.

Third-party material: vendor/ilmentufa (MIT, see its LICENSE and SOURCE.md); tests/cll/cll_examples.json (The Complete Lojban Language, CC-BY-SA-equivalent licence, see tests/cll/NOTICE.md).
