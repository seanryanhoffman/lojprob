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
- tools/check_words.py: availability (offline snapshot + `--live` lookup) and sound-alike rules. tools/new_words.json holds the four words; tools/data/ holds the cmavo snapshot (1,717 words) and the last live check (all four free, 18 Dec 2026). Tested offline by tests/tools/test_check_words.py (the old placeholders must clash for the right reason).
- tests/grammar/cases.json + cases.test.js: 34 grammatical, 15 ungrammatical and 6 trap sentences, every tree read and recorded. Covers each word with comparison prefixes, negative numbers, `xo`, negation, tense, `xu`, nesting, connectives, descriptions, all places, and a full update chain (−10 + 7 + 4 − 3 = −2 dB, 38.7%). The test also checks the diff file is current and every new word and placeholder is covered.
- tests/prototype/proposal_examples.json moved to the final forms; all 17 trees re-read.

*Decided by Claude (tooling and docs):* the sound-alike rules above; `tools/` folder; parse command fixed in README and the verify skill (run_camxes.js needs an absolute parser path); CLAUDE.md now points at check_words.py, since the dictionary is reachable from the shell; PROPOSAL.md got a note mapping placeholders to final forms (the approved text is otherwise unchanged).

*Found while testing (input for M3 Spec):*
- `la'a'o` covers the word it follows; at the start it covers the sentence; at the end it covers only the last word (trap). It takes no `nai`: opposite odds need a negative number.
- The missing-`kei` trap also hits `ja'o'o`'s x3/x4 and `cu'o'o`'s holder (`fi`).
- Weak spot of the `'o` pattern: dropping the `'o` of `la'a'o` or `cu'o'o` leaves valid Lojban with another meaning (`ci la'a ba carvi`, `ci cu'o`). `cu'o'o` also has one sound-alike outside its class, `su'o'o`. The course should drill saying the `'o`.
- Open for the spec: what `xo la'a'o` asks (the listener's belief, like `pei`?), how `la'asai ci la'a'o` combines, and what two stacked indicators (`pa la'a'o re la'a'o`) mean.

## Next

M2 Lexicon (see PLAN.md). It should also make lexicon/lexicon.json the single source of the word list (replacing tools/new_words.json).

## Waiting on Sean

Nothing for M1. M2 will ask him to approve the definitions.
