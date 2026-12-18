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

## Next

M3 Spec (see PLAN.md). Use lexicon/lexicon.json for definitions (don't restate them differently) and settle the M1 and M2 "Found" items above: `xo la'a'o` is settled (listener); still open are how `la'asai ci la'a'o` combines, stacked indicators, and text-initial scope.

## Waiting on Sean

Nothing for M2. Whether to merge the milestone branches into `main` (M1 and M2 are on `claude/gallant-sagan-azqfrj`).
