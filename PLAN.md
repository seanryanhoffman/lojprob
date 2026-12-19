# Plan

Lojprob v1, built one milestone per Claude Code session. A separate fresh session reviews each milestone before the next starts. BRIEF.md says what Sean wants and why; PROPOSAL.md is the approved design; docs/research-notes.md holds the verified facts and known traps. Read all three before starting a milestone.

## How every milestone works

1. Read PROGRESS.md to see where things stand, then do only the next unfinished milestone.
2. Done means: its deliverables exist, `bash scripts/check.sh` passes, and the milestone's own checks keep running later. scripts/check.sh is locked for Claude, so add checks as test files it picks up by itself: `tests/**/*.test.js` (run with node) or `tests/**/test_*.py` (run with python3, standard library only unless a dependency is added on purpose). Each must exit 0 on success. If check.sh itself must change, propose the exact lines to Sean.
3. Update PROGRESS.md: what was done, what was decided, what's left, anything Sean must answer.
4. Stop at anything in "Needs Sean" and ask him in plain language, with your recommendation first.
5. If the same mistake happens twice, fix it in the system: a test, a check, or a line in CLAUDE.md.

## File layout (decided)

| Path | Holds |
| --- | --- |
| grammar/lojprob.peg | camxes.peg plus Lojprob's additions; the only grammar source |
| tools/ | check_words.py (word availability and sound-alikes; reads the word list from the lexicon), parse.js (parse tree of a sentence, and whether standard camxes agrees), lint.py (trap checker), dictionary_entries.py (paste-ready dictionary entries), data/ (dictionary snapshot, last live check) |
| build/ | built parser (git-ignored; scripts/build-parser.sh makes it) |
| lexicon/lexicon.json | every new word and every convention on existing words (schema in lexicon/schema.json); the single source of the word list |
| SPEC.md | the plain-language specification |
| semantics/ | translation rules and the Python translator |
| corpus/corpus.json | the example corpus (100+ sentences) |
| course/ | learner's introduction, as Markdown plus course.json for the learning app |
| tests/ | regression, grammar, corpus and translator tests |
| vendor/ilmentufa/ | standard camxes, pinned and unmodified |

Course-import shape: every word, sentence and lesson has a stable `id` (kebab-case, never reused), and corpus and course entries reference lexicon ids, so the learning app (seanryanhoffman/logic) can import them without parsing prose.

## Milestones

### M1 Grammar
Deliver: final word forms (after Sean's OK), grammar/lojprob.peg, a word-availability check (tools/check_words.py: live lensisku lookup via the API in docs/research-notes.md, plus a sound-alike check against existing cmavo), and a grammar test file tests/grammar/cases.json of grammatical and ungrammatical sentences with expected trees. Keep the CLL regression (tests/regression.js) at 1,370 identical trees.
Needs Sean: the final forms of the four words (placeholders `lei'a`, `cu'o'e`, `jei'e`, `nu'ei`). Give him 2 or 3 checked candidates per word with a one-line reason each. Done 18 Dec 2026: `la'a'o`, `cu'o'o`, `ja'o'o`, `ku'a'o`.

### M2 Lexicon
Deliver: lexicon/schema.json and lexicon/lexicon.json: for each word its form, selma'o, place structure, plain definition, formal meaning, examples (ids), and notes. Make the lexicon the single source of the word list: point tools/check_words.py and tests/grammar/cases.test.js at it and retire tools/new_words.json. Include the soft anchors for the `la'a` scale as entries of kind "convention". check.sh validates the schema and that every example id exists.
Needs Sean: approve the definitions. Done 18 Dec 2026: definitions approved, with x3 of `cu'o'o` = speaker in statements and listener in questions, `ku'a'o` chained for three or more clues, and bare `la'a` / `la'anai` as above / below 0 dB with no number.

### M3 Spec
Done 18 Dec 2026 (Sean delegated the review).
Deliver: SPEC.md in plain language: every addition, its formal meaning, how it meets existing grammar (scope of indicators, interaction with negation, tense, questions, `sei`, abstractions), the deciban rules (adding, overlap, conditioning), and the open questions from PROPOSAL.md with what was decided.
Needs Sean: review.

### M4 Semantics
Done 18 Dec 2026.
Deliver: semantics/RULES.md (translation from Lojprob into Halpern's combined first-order probability logic; dB claims with comparison prefixes as linear inequalities in the Fagin–Halpern–Megiddo fragment) and a Python translator for the core subset: the four new words, `la'a` + scale, `cu'o`, quantified sumti (`so'e lo`, `ci lo pano`), `roi`, `ja'o`/`za'a` sequences. It reads camxes parse trees and outputs formulas; a small finite-model checker evaluates them. Tests compare each corpus sentence's translation with its stated formal meaning.
Needs Sean: nothing unless a rule changes a decision.

### M5 Corpus
Deliver: corpus/corpus.json with at least 100 sentences across everyday speech, reasoning out loud and updating beliefs, each with id, text, word-by-word gloss, English, formal meaning, expected tree, and translator output check; plus ungrammatical and "parses but wrong" cases (see the traps in docs/research-notes.md). Every sentence must parse and match its expected tree and formal meaning. Read every tree before accepting it.
Needs Sean: a spot-check of ten sentences. Done 18 Dec 2026, spot-check delegated; the ten picked for Sean are listed in PROGRESS.md.

### M6 Learner's introduction
Deliver: course/intro.md for someone who knows basic Lojban, short lessons with drills (the anchor table, adding evidence, the overlap habit, counts as natural frequencies), and course/course.json referencing lexicon and corpus ids.
Needs Sean: review. Done 18 Dec 2026, review delegated; Sean can read course/intro.md when convenient.

### M7 Wrap-up
Deliver: OPEN-QUESTIONS.md (open questions, weak spots, next steps), README updated, and scripts/check.sh running every test above.
Needs Sean: nothing. Done 18 Dec 2026.
