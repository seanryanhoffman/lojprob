# Progress

## Done before M1 (18 Dec 2026, claude.ai chat)

- Research (docs/research-notes.md), questions answered by Sean, proposal approved (PROPOSAL.md). Sean's decisions: strict superset; credence and frequency kept apart (Halpern); decibans as the default exact number; `la'a` + strength suffixes as the rough scale with soft anchors (+3, +10, +20); an indicator word plus predicate words, no new grammar rules; this repo, built in Claude Code. He then asked for a word for correlated clues: added `nu'ei` (overlap in decibans).
- Prototype grammar: grammar/lojprob.peg = camxes.peg + 4 placeholder words in MAI and MOI (grammar/lojprob-vs-camxes.diff).
- Tests: tests/regression.js (all 1,370 CLL examples that standard camxes parses give identical trees; none newly parse) and tests/prototype/examples.test.js (17 proposal examples, each with a reviewed expected tree, including 2 "parses but wrong" traps).
- Repo setup per Sean's standard: .claude/settings.json deny rules and edit locks, Stop hook, scripts/check.sh, CI, verify skill, REVIEW.md.

## Next

M1 Grammar (see PLAN.md). First step: propose final word forms to Sean.

## Waiting on Sean

Nothing yet.
