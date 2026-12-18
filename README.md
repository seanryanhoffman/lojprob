# Lojprob

A probabilistic branch of Lojban: degrees of belief, evidence and updating, precise enough to speak aloud and think in. Every valid Lojban sentence stays valid and keeps its meaning.

- BRIEF.md: what Sean wants and why.
- PROPOSAL.md: the approved design (approach, new words, examples, risks).
- PLAN.md / PROGRESS.md: the milestones and where they stand.
- docs/research-notes.md: verified facts, sources and known traps.

Check everything: `bash scripts/check.sh` (needs Node.js).

Parse a sentence: `bash scripts/build-parser.sh && node vendor/ilmentufa/run_camxes.js -p build/lojprob.js -m CN "ci lei'a ba carvi"`.

Third-party material: vendor/ilmentufa (MIT, see its LICENSE and SOURCE.md); tests/cll/cll_examples.json (The Complete Lojban Language, CC-BY-SA-equivalent licence, see tests/cll/NOTICE.md).
