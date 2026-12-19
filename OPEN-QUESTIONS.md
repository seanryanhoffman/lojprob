# Open questions, weak spots and next steps

Written at the end of M7 (18 Dec 2026), updated 19 Dec. Everything in PLAN.md is built and `bash scripts/check.sh` checks it on every push. This file is what is still open, what is weak, and what to do next, recommendation first.

## OPEN QUESTIONS FOR SEAN

*Decisions taken on your behalf: settled*

On 18 Dec Sean asked Claude to finish M3 to M7 without stopping for approval, and on 19 Dec he said to go with the recommended option on everything, so all seven are kept as decided: text-initial `la'a'o` and `la'a` cover the first sentence only while text-initial evidentials cover the whole text; a rough word and an exact number must agree, the exact number being the meaning; band edges at 1.5, 6.5 and 15.5 dB; ranges as two stacked bounds; `so'a`, `so'i`, `so'u` left vague; no `mu'ei` in v1; six course lessons. The corpus spot-check and the read of course/intro.md were waived. All remain changeable; SPEC.md section 8 records who decided each.

*Register the four words in the dictionary: ready, needs Sean's login*

The experimental cmavo space fills fast: three of the first candidates in the proposal had been taken since 2024. `la'a'o`, `cu'o'o`, `ja'o'o` and `ku'a'o` were still free in a live check on 19 Dec (`python3 tools/check_words.py --live`). Adding them means signing in to the Lojban dictionary (lensisku / jbovlaste) under your own account, which Claude can't and shouldn't do for you. `python3 tools/dictionary_entries.py` prints the four entries ready to paste (word, type, selma'o, definition in dictionary notation, notes, gloss words), built from the approved lexicon. Recommendation: do it soon.

*`cu'o'o` sounds a little like `su'o'o`*

The word check warns that `cu'o'o` differs from the experimental number word `su'o'o` only by c/s. They sit in different word classes (MOI and PA), so the parser never confuses them, but a listener might. The form was approved in M1; this is listed so the near-rhyme stays a conscious choice.

*Sharing it with Lojbanists*

The community once added probability words to MAI and later marked one deprecated (PROPOSAL.md, risks). Lojprob is its own branch, so this is about reception, not correctness. Recommendation: before sharing widely, have one fluent Lojbanist read the corpus for naturalness (see weak spots).

## WEAK SPOTS

*No fluent human has read the corpus*

Every sentence parses, every tree was read, every formal meaning is machine-checked and every update adds up. None of that shows the Lojban sounds natural. One small example: the corpus uses `ba snime` for "it will snow", but `snime` means "x1 is snow", so strictly it says "something will be snow". It is common loose usage; a careful speaker might prefer another phrasing.

*Parse-but-wrong sentences need a checker, and the checker knows only the recorded traps*

Twelve traps are recorded (docs/research-notes.md). Two slips of Claude's own were caught late in this project: ninety written as `sozo`, which parses because `zo` quotes the next word, was caught only by reading the tree; evidence missing a tense was caught by the test that adds up updates. `python3 tools/lint.py` now flags every recorded trap in new text, and is silent on all correct sentences in the project, but a new kind of trap will still only be found by reading a tree.

*The translator covers a core, not the whole language*

It refuses tanru, `sei` comments, descriptions made from a probability word, more than one quantified sumti in a bridi, non-logical connectives and most indicators (semantics/RULES.md section 7). All 111 good corpus sentences are inside the core; two grammar cases are not.

*Overlap numbers are estimates*

The overlap word makes the double-counting problem sayable, and the course drills the question, but people will guess the size of an overlap. The background form of `ja'o'o` (weigh a clue given the clues already counted) is the more honest route and may deserve more weight in the course.

*Belief sentences are attitudes, not facts about the world*

`la'a'o` sentences translate to attitude lines that a model checks against the speaker's own probabilities, following Lojban's treatment of attitudinals. Whether "probably" sentences have truth conditions is still argued in semantics; `cu'o'o` exists for when you need a plain claim.

*The model checker is small*

It checks formulas on hand-built finite models. Vague quantifiers are left undecided, and "= n" for whole decibans means within 0.5 dB (rounding). It is a test tool, not a reasoner.

## NEXT STEPS

Recommended order:

1. Done 19 Dec: the decisions above, kept as recommended.
2. Sean: register the four words in the dictionary, pasting from `python3 tools/dictionary_entries.py`.
3. Import lexicon/lexicon.json, corpus/corpus.json and course/course.json into the learning app (seanryanhoffman/logic) and adjust their shape to whatever it needs. The formats are documented inside each file and checked by tests, but no app has read them yet.
4. Done 19 Dec: `tools/lint.py` flags the recorded traps (an indicator after the last word, a dropped `'o`, `zo` inside a number, a place swallowed for lack of `kei`, `sei` without `se'u`, `.e` in an overlap claim, two numbers or a mismatched rough word on one claim) and gives hints for sentences that don't parse. A learning app can run it on what a learner writes.
5. A fluent Lojbanist reads the corpus for naturalness.
6. Grow the translator: `sei` comments and descriptions made from probability words first, since both appear in the grammar cases.
7. Export the formal meanings to ProbLog (the proposal's "later"), so the update examples can be run by a real probabilistic reasoner.
8. Spaced-repetition drills for the anchor table, generated from the lexicon's anchors.
