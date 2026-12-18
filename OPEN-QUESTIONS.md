# Open questions, weak spots and next steps

Written at the end of M7 (18 Dec 2026). Everything in PLAN.md is built and `bash scripts/check.sh` checks it on every push. This file is what is still open, what is weak, and what to do next, recommendation first.

## OPEN QUESTIONS FOR SEAN

*Decisions Claude took on your behalf*

On 18 Dec you asked Claude to finish M3 to M7 without stopping for approval, so these were decided by Claude with its recommended option. Each is easy to change now and harder once people learn the language. Recommendation: read them in this order and say "keep" or "change" to each.

1. Text-initial `la'a'o` and `la'a` cover the first sentence only, while text-initial evidentials such as `za'a` cover the whole text, as the CLL says (SPEC.md section 5). The split is principled (a degree of belief belongs to one claim; a source of knowledge can colour a passage) but it is one more thing to learn.
2. A rough word and an exact number on one claim must agree, or it is a slip; the exact number is the meaning (SPEC.md section 5).
3. The bands of the rough words have edges halfway between anchors: 1.5, 6.5 and 15.5 dB (SPEC.md section 4).
4. Ranges are two stacked bounds, `su'o ci la'a'o su'e pano la'a'o`, rather than a new range form.
5. `so'a`, `so'i` and `so'u` stay vague, as in Lojban.
6. No `mu'ei` (camxes-beta's possible-worlds word) in v1.
7. The course has six lessons, not the plan's four topics: it adds an exact-number lesson before evidence and a traps lesson at the end.

Also waiting on you, not blocking: the ten-sentence corpus spot-check listed in PROGRESS.md under M5, and a read of course/intro.md.

*Register the four words in the dictionary*

The experimental cmavo space fills fast: three of the first candidates in the proposal had been taken since 2024. `la'a'o`, `cu'o'o`, `ja'o'o` and `ku'a'o` were free when M1 checked them, and `python3 tools/check_words.py --live` re-checks them. Recommendation: add them to the Lojban dictionary (lensisku / jbovlaste) under your account soon, with the plain definitions from lexicon/lexicon.json. That is a public action, so it is yours to take.

*`cu'o'o` sounds a little like `su'o'o`*

The word check warns that `cu'o'o` differs from the experimental number word `su'o'o` only by c/s. They sit in different word classes (MOI and PA), so the parser never confuses them, but a listener might. The form was approved in M1; this is listed so the near-rhyme stays a conscious choice.

*Sharing it with Lojbanists*

The community once added probability words to MAI and later marked one deprecated (PROPOSAL.md, risks). Lojprob is its own branch, so this is about reception, not correctness. Recommendation: before sharing widely, have one fluent Lojbanist read the corpus for naturalness (see weak spots).

## WEAK SPOTS

*No fluent human has read the corpus*

Every sentence parses, every tree was read, every formal meaning is machine-checked and every update adds up. None of that shows the Lojban sounds natural. One small example: the corpus uses `ba snime` for "it will snow", but `snime` means "x1 is snow", so strictly it says "something will be snow". It is common loose usage; a careful speaker might prefer another phrasing.

*Parse-but-wrong sentences are caught only by reading trees*

Twelve traps are recorded (docs/research-notes.md). Two slips of Claude's own were caught late in this project: ninety written as `sozo`, which parses because `zo` quotes the next word, was caught only by reading the tree; evidence missing a tense was caught by the test that adds up updates. The tests catch such slips in sentences already in the files, not in new text a learner writes.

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

1. Sean: the decisions and reads above.
2. Sean: register the four words in the dictionary.
3. Import lexicon/lexicon.json, corpus/corpus.json and course/course.json into the learning app (seanryanhoffman/logic) and adjust their shape to whatever it needs. The formats are documented inside each file and checked by tests, but no app has read them yet.
4. A linter that reads any Lojprob text and flags the recorded traps: an indicator after the last word, `zo` inside a number, a `ja'o'o` or `ku'a'o` whose later places are swallowed for lack of `kei`, two numbers on one claim, a rough word that misses its number. Most of these can be read off the parse tree, so this would catch for learners what tree-reading caught here.
5. A fluent Lojbanist reads the corpus for naturalness.
6. Grow the translator: `sei` comments and descriptions made from probability words first, since both appear in the grammar cases.
7. Export the formal meanings to ProbLog (the proposal's "later"), so the update examples can be run by a real probabilistic reasoner.
8. Spaced-repetition drills for the anchor table, generated from the lexicon's anchors.
