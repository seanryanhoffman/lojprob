---
name: verify
description: Prove a Lojprob change works beyond scripts/check.sh by parsing and reading the sentences it touches. Use before calling a milestone or grammar change done.
---
1. `bash scripts/check.sh`.
2. For every sentence the change adds or touches, print its tree: `node vendor/ilmentufa/run_camxes.js -p "$PWD/build/lojprob.js" -m CN "SENTENCE"` (absolute path; a relative one fails) (and `-std` for plain Lojban). Read each tree against the gloss: which words form each sumti, where each abstraction ends, what each indicator attaches to.
3. Try the known traps in docs/research-notes.md on any new construction (missing `se'u`, missing `kei`, a tag before a sumti, an indicator at the end, a dropped final `'o`). Record new traps in tests/grammar/cases.json as kind "trap".
4. Recompute every deciban figure the change states (python3 one-liner) and compare.
5. Report what you checked and anything that surprised you in PROGRESS.md.
