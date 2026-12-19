# Progress

## Done before M1 (18 Dec 2026, claude.ai chat)

- Research (docs/research-notes.md), questions answered by Sean, proposal approved (PROPOSAL.md). Sean's decisions: strict superset; credence and frequency kept apart (Halpern); decibans as the default exact number; `la'a` + strength suffixes as the rough scale with soft anchors (+3, +10, +20); an indicator word plus predicate words, no new grammar rules; this repo, built in Claude Code. He then asked for a word for correlated clues: added `nu'ei` (overlap in decibans).
- Prototype grammar: grammar/lojprob.peg = camxes.peg + 4 placeholder words in MAI and MOI (grammar/lojprob-vs-camxes.diff).
- Tests: tests/regression.js (all 1,370 CLL examples that standard camxes parses give identical trees; none newly parse) and tests/prototype/examples.test.js (17 proposal examples, each with a reviewed expected tree, including 2 "parses but wrong" traps).
- Repo setup per Sean's standard: .claude/settings.json deny rules and edit locks, Stop hook, scripts/check.sh, CI, verify skill, REVIEW.md.

## M1 Grammar: done (18 Dec 2026, Claude Code)

*Decided by Sean:* the four word forms `la'a'o` (MAI, was `lei'a`), `cu'o'o` (MOI, was `cu'o'e`), `ja'o'o` (MOI, was `jei'e`), `ku'a'o` (MOI, was `nu'ei`). Pattern: existing word + `'o` = its deciban version. He chose the recommended set out of 2 or 3 checked candidates per word.

*Why the placeholders went:* each was one letter from an existing word in its class or about probability (`lai'a`, `cu'oi'e`, `jei'o`, `mu'ei`), so a mishearing would parse with another meaning. Details in docs/research-notes.md, Word-form availability.

*Delivered:*
- grammar/lojprob.peg with the final forms; still two changed lines (lojprob-vs-camxes.diff). CLL regression: 1,370/1,370 identical, none newly parse.
- tools/check_words.py: availability (offline snapshot + `--live` lookup) and sound-alike rules. tools/new_words.json held the four words (retired in M2: the lexicon is now the word list); tools/data/ holds the cmavo snapshot (1,717 words) and the last live check (all four free, 18 Dec 2026). Tested offline by tests/tools/test_check_words.py (the old placeholders must clash for the right reason).
- tests/grammar/cases.json + cases.test.js: 34 grammatical, 15 ungrammatical and 6 trap sentences, every tree read and recorded. Covers each word with comparison prefixes, negative numbers, `xo`, negation, tense, `xu`, nesting, connectives, descriptions, all places, and a full update chain (−10 + 7 + 4 − 3 = −2 dB, 38.7%). The test also checks the diff file is current and every new word and placeholder is covered.
- tests/prototype/proposal_examples.json moved to the final forms; all 17 trees re-read.

*Decided by Claude (tooling and docs):* the sound-alike rules above; `tools/` folder; parse command fixed in README and the verify skill (run_camxes.js needs an absolute parser path); CLAUDE.md now points at check_words.py, since the dictionary is reachable from the shell; PROPOSAL.md got a note mapping placeholders to final forms (the approved text is otherwise unchanged).

*Found while testing (input for M3 Spec):*
- `la'a'o` covers the word it follows; at the start it covers the sentence; at the end it covers only the last word (trap). It takes no `nai`: opposite odds need a negative number.
- The missing-`kei` trap also hits `ja'o'o`'s x3/x4 and `cu'o'o`'s holder (`fi`).
- Weak spot of the `'o` pattern: dropping the `'o` of `la'a'o` or `cu'o'o` leaves valid Lojban with another meaning (`ci la'a ba carvi`, `ci cu'o`). `cu'o'o` also has one sound-alike outside its class, `su'o'o`. The course should drill saying the `'o`.
- Open for the spec: what `xo la'a'o` asks (the listener's belief, like `pei`?), how `la'asai ci la'a'o` combines, and what two stacked indicators (`pa la'a'o re la'a'o`) mean.

## M2 Lexicon: done (18 Dec 2026, Claude Code)

*Branch note:* M1 was only on branch `claude/dreamy-feynman-v3hz13`, never merged into `main` and with no pull request. This session's branch (`claude/gallant-sagan-azqfrj`) was fast-forwarded onto it, so it holds M1 and M2. `main` still holds only the first commit; merging is Sean's call.

*Decided by Sean (approved the drafts as shown):*
- Definitions and place structures of `la'a'o`, `cu'o'o`, `ja'o'o`, `ku'a'o` as now in lexicon/lexicon.json.
- Whose belief an empty x3 of `cu'o'o` means: the speaker in a statement, the listener in a question, at the time the tense points to (now if none). The same rule says `xo la'a'o` asks the listener's number, and gives the holder of `ja'o'o`'s and `ku'a'o`'s probabilities, so neither has a holder place.
- `ku'a'o` with three or more clues: chain. Each new clue's overlap is with all clues already counted, said as one event in x2 (`lo nu ... kafke gi'e tatpi kei`). Exact in any order; one subtraction per clue.
- Soft anchors: `la'acai` +20, `la'asai` +10, `la'aru'e` +3, `la'acu'i` 0, `nai` forms mirrored (all "about", read as `ji'i n la'a'o`); new: bare `la'a` = above 0 dB and `la'anai` = below 0 dB, no number.

*Delivered:*
- lexicon/schema.json (JSON Schema 2020-12) and lexicon/lexicon.json: 4 words and 9 conventions (the `la'a` scale), each with a stable kebab-case id (apostrophe spelled h: `lahaho`, `laha-nai-sai`), plain definition, places with what an empty place means, formal meaning (notation at the top of the file), example ids, pitfall ids (trap and bad sentences), notes, status and approval date. Anchors carry decibans, odds, percent, IPCC term and their exact `la'a'o` equivalent.
- tests/lexicon/lexicon.test.js: validates the lexicon against the schema with a small built-in validator (fails on any schema keyword it doesn't support, and self-tests that it catches broken entries); checks entry ids are unique and distinct from sentence ids; every example names a good sentence that uses the form, every pitfall a trap or bad sentence; places run x1, x2...; form = base + `'o`; anchor odds and percent recomputed from decibans; each `ji'i n la'a'o` equivalent parses (Lojprob only, tree read) with n equal to the anchor; and the words the grammar adds equal the lexicon's words. Each check was confirmed to fail on a deliberately broken lexicon.
- Single source: tools/check_words.py and tests/grammar/cases.test.js read the word list from the lexicon; tools/new_words.json is deleted.
- tests/grammar/cases.json: 14 new sentences, every tree read: all nine `la'a` scale forms, `cuhoho-question`, `jahoho-fever`, `kuhaho-chain`, `update-chain-three` (−2 + 6 − 2 = +2 dB, 61.3%) and trap `trap-kuhaho-chain-e`. Now 47 good, 15 bad, 7 trap.

*Decided by Claude (layout and tooling):* sentence ids live only in tests/grammar/cases.json for now (`sentence_sources` in the lexicon; add corpus/corpus.json there in M5); no new npm dependency for schema validation; anchor equivalents as a field rather than prose, so the test can parse them.

*Found (input for M3 Spec):*
- At the very start of a text, Lojban's rule makes an indicator cover everything after it (CLL ch. 13), not just the first sentence. M1's `update-chain` starts that way. `update-chain-three` starts with `.i` so its first `la'a'o` covers the first sentence only. SPEC should say how a later `la'a'o` replaces a text-initial one, and whether the course teaches the leading `.i`. Trap 11 in docs/research-notes.md.
- Joining counted clues with `.e` in `ku'a'o`'s x2 splits the claim in two (trap 10).
- `la'anairu'e` parses as `la'a` + `nai`, then `ru'e`, matching the CLL chart's spelling.

## M3 Spec: done (18 Dec 2026, Claude Code, same session as M2)

*How this milestone ran:* after approving M2, Sean merged M1 and M2 into `main` ([seanryanhoffman/lojprob#1](https://github.com/seanryanhoffman/lojprob/pull/1)) and asked Claude to finish M3 to M7 in this session, taking its recommended option wherever PLAN.md says "Needs Sean". Each such decision is marked "Claude (delegated)" in SPEC.md section 8 so he can revisit it. No fresh-session review has run on M3 to M7 yet.

*Delivered:*
- SPEC.md: what stays the same, decibans and conversions, the four words, the `la'a` scale with bands, how the words meet Lojban grammar (scope, start of text, ranges and stacking, rough plus exact, negation, tense, questions, `sei`, abstractions, nesting, descriptions, dropped `'o`), the deciban rules (one clue, several, chaining, conditioning, rivals, statistics to beliefs), formal meaning in brief, decisions on every open question, known traps.
- tests/docs/docs.test.js: every example in the docs written as `sentence` [id] must exist with exactly that text in the lexicon's sentence_sources; any untagged code span that parses as a whole sentence fails. Runs over SPEC.md, semantics/RULES.md, course/intro.md, OPEN-QUESTIONS.md and README.md when they exist.
- 12 new grammar cases, trees read: `lahaho-range`, `lahaho-first-sentence`, `sei-cuhoho`, `cuhoho-inner-negation`, `cuhoho-inner-tense`, `cuhoho-holder-named`, `cuhoho-duhu`, `cuho-percent`, `kuhaho-basic`, `quant-most`, traps `trap-lahaho-two-numbers`, `trap-sei-no-sehu`. Now 57 good, 15 bad, 9 trap.
- Lexicon version 2: anchors carry a band (edges halfway between anchors at 1.5, 6.5, 15.5 dB); the lexicon test checks each anchor sits inside its band, edges aren't whole numbers and the bands tile the scale. `la'a'o`'s notes now give the M3 scope and stacking decisions.

*Decided by Claude (delegated):* ranges (stacked `la'a'o` with `su'o`/`su'e`; `gi'e` for `cu'o'o`); text-initial `la'a'o`/`la'a` covers the first sentence only; with rough and exact together the exact number wins and a mismatch is a slip; band edges; `so'a`/`so'i`/`so'u` stay vague; no `mu'ei` in v1. Reasons are in SPEC.md.

## M4 Semantics: done (18 Dec 2026, Claude Code, same session)

*Delivered:*
- semantics/RULES.md: the foundation (Halpern's combined logic; dB claims as Fagin–Halpern–Megiddo linear inequalities), the output format (ASSERT / ATT / EVID / ASK lines), the formula language, ten sentence rules, worked examples, the model checker's semantics and what is outside the core.
- semantics/parse_tree.js: runs the Lojprob parser and prints JCN trees, the same trees recorded as `expect_tree`, as JSON.
- semantics/translate.py (standard library): translates the core subset: the four new words with comparison prefixes, `xo` and holders; `la'a` with its scale (bands read from the lexicon); `cu'o`; `ju'o`, `xu`, evidentials; tense on events and on beliefs; `na`; `gi'e`; `.i`/`.ije`; quantified sumti (`so'e lo`, `ci lo pano`); `roi`; indicators on a word ({focus}). It reports slips (two exact numbers on one claim, a rough word whose band misses the number, `n cu'o` above 1) and names anything outside the core. `--linear` prints the linear-inequality form.
- semantics/model.py: finite-model checker (worlds with facts and extensions, one measure per holder).
- tests/semantics/test_translate.py: RULES.md's examples must equal the translator's output; 31 chosen grammar cases have pinned translations; slips are reported; 55 of 57 good grammar cases translate (the other two are outside the core); the Alice update chain checks true on a model built from its numbers and the exact posterior is −2.0 dB; a wrong overlap checks false; quantifiers, bands, holders, belief time and questions. It also checks corpus/corpus.json once M5 creates it.

*Found and fixed:* M1's case `lahaho-with-laha` (`la'asai ci la'a'o`) combined "very likely" with +3 dB, which the M3 rule makes a slip. The case is now `la'asai pano la'a'o ba carvi`, and the old text is trap `trap-laha-mismatch`. SPEC.md was updated to match.

*Decided by Claude:* Python standard library; the translator reads JCN trees, so it works on exactly the grouping a person checked; facts in models are the translator's own atom strings; "= n" for whole decibans is true within 0.5 dB (rounding), "≈ n" within max(1, 0.2·|n|) dB.

## M5 Corpus: done (18 Dec 2026, Claude Code, same session)

*Delivered:*
- corpus/corpus.json: 119 sentences. 106 good (42 everyday, 38 reasoning, 26 updating passages) and 13 mistakes (6 that don't parse, 7 traps). Each good sentence has id, text, word-by-word gloss, English, the lexicon ids it uses, its formal meaning (the translator's lines), whether the translator covers it, and its parse tree. All 106 good sentences are inside the translator's core. Every tree was read.
- tests/corpus/corpus.test.js: shape and ids (unique across all sentence sources), trees, standard camxes rejects every sentence with a new word and gives the identical tree for the rest, bad ones don't parse, `uses` matches the text, and every updating passage adds up: start + evidence − overlap equals the conclusion or lands in its band (23 passages checked). tests/semantics/test_translate.py checks every formal meaning.
- tools/parse.js: prints a sentence's tree and whether standard camxes agrees, for adding sentences later.
- The lexicon lists corpus/corpus.json as a sentence source; each word now also cites two corpus sentences as examples.

*Found and fixed:* the arithmetic check caught `late-rain-update`, whose evidence was about Bob being late (no tense) while the beliefs were about him being late in future; the evidence now has `ba`. The translator spread an evidential at the start of a text over every sentence even after a leading `.i`, which the research notes say limits it to the first sentence; fixed, with a test and corpus sentence `see-grey-then-conclude`.

*For Sean's spot-check (delegated, do when convenient):* `rain-plus-three`, `bob-gives-snow`, `late-given-rain`, `cough-vs-tired`, `grey-given-hot`, `cough-fever-rival`, `robin-flies`, `see-grey-then-conclude`, `three-clue-chain-update`, `count-to-belief`. Read the English and the gloss; say if any reads wrong.

## M6 Learner's introduction: done (18 Dec 2026, Claude Code, same session)

*Delivered:*
- course/intro.md: six short lessons for someone who knows basic Lojban, each with drills and answers: the anchor table, saying the exact number, adding evidence, the overlap habit, counts as natural frequencies, traps. Every Lojban sentence in it is a tagged corpus or grammar-case sentence (the docs test enforces this).
- course/course.json: the same lessons with ids (`lesson-anchors` ... `lesson-traps`), the lexicon ids each teaches, the sentence ids each shows, and 25 drills (number, choose, fix). Number drills carry a check that recomputes the answer.
- tests/course/course.test.js: lessons match intro.md's headings in order; each lesson's sentences are exactly the ones its section shows; every lexicon entry is taught; drill counts match intro.md; every answer is recomputed (updates, odds to decibans, percent, rough-word bands); a wrong choice that is also right fails.
- Corpus: 6 new sentences for the counts lesson (a cough problem told once as counts and once in decibans, both landing on −3.5 dB) and trap `trap-zo-for-zero`. Now 125 sentences.

*Found and fixed:* I first wrote ninety as `sozo`. It parses, because `zo` quotes the next word, so the parser read "eighteen of the nine 'kanro'". Caught by reading the tree. Ninety is `sono`; the slip is now trap 12 in docs/research-notes.md and a trap sentence in the course.

*Decided by Claude (delegated review):* six lessons instead of the plan's four topics (an exact-number lesson is needed before evidence, and a traps lesson collects the parse-but-wrong cases); answers right after each lesson's drills.

## M7 Wrap-up: done (18 Dec 2026, Claude Code, same session)

*Delivered:* OPEN-QUESTIONS.md (decisions to confirm, registering the words, weak spots, next steps in recommended order); README lists every part of the project and how to parse, translate and check; RULES.md corrected on out-of-core corpus sentences. scripts/check.sh already runs every test: the CLL regression, grammar cases, lexicon, docs, corpus, course, prototype, translator and word-check tests.

*Verified (verify skill, M5 to M7):* check.sh passes; tools/parse.js gives the same trees as run_camxes; every corpus tree, including the six added in M6, was read against its gloss; the known traps tried on the new decimal and count sentences (dropped `'o`, indicator at the end) behave like the recorded traps, with no new kind; every deciban and percent figure in the corpus English, course/intro.md, course/course.json and OPEN-QUESTIONS.md was recomputed and matches. The surprises were the two slips already noted under M5 and M6 (a missing tense, and `sozo`). The `zo` trap is recorded in corpus/corpus.json rather than tests/grammar/cases.json; both are sentence sources and ids are unique across them.

## After M7 (19 Dec 2026, Claude Code, same session)

*Sean's answer:* go with the recommended option on everything. The seven delegated decisions are kept (SPEC.md section 8 now says so), and the corpus spot-check and course read are waived.

*Delivered:*
- tools/lint.py: the trap checker from OPEN-QUESTIONS.md's next steps. It flags every recorded trap: an indicator after the last word, a dropped `'o`, `zo` inside a number, a place swallowed for lack of `kei` (read off the parse tree), `sei` without `se'u`, `.e` in an overlap claim, a fraction of a deciban where a probability was meant, and the translator's slips. For sentences that don't parse it hints at a missing number, a draft word, a one-letter misspelling, or a word in the wrong role. tests/tools/test_lint.py: silent on every good sentence in the project (168), each of the 18 traps triggers its own rule, every bad sentence is reported as not parsing.
- tools/dictionary_entries.py: the four words as dictionary entries ready to paste, built from the lexicon (test: tests/tools/test_dictionary_entries.py). A live check on 19 Dec found all four still free.

## Next

The plan is finished. Remaining next steps are in OPEN-QUESTIONS.md: importing into the learning app (another repository), a fluent Lojbanist's read, and optional growth (translator coverage, ProbLog export, anchor-table flashcards).

## Waiting on Sean

One thing, when convenient: register the four words in the Lojban dictionary under his account, pasting from `python3 tools/dictionary_entries.py`. Nothing else.
