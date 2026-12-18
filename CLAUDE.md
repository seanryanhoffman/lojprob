# Lojprob

- Sean owns the language. New words, grammar rules and final definitions need his OK; file layout, tooling, tests and doc wording are yours to decide (tell him afterwards). He isn't a linguist or logician yet and isn't very technical: explain choices in plain language, recommendation first.
- Work one milestone per session from PLAN.md, and keep PROGRESS.md current so a fresh session can pick up or review.
- Model-written Lojban is often wrong. Every Lojban or Lojprob sentence must parse with build/lojprob.js AND you must read its parse tree to confirm the words group as intended; record that tree as `expect_tree`. Known traps are in docs/research-notes.md.
- Look words up, don't recall them: the dictionary API is reachable through WebFetch, not the shell (see docs/research-notes.md for the URL and how a missing word looks).
- vendor/ilmentufa/ is upstream code, pinned and unmodified. Grammar changes go in grammar/lojprob.peg only, and must keep tests/regression.js at 1,370 identical trees.
- Keep Lojban in code formatting in any rich-text output: editors turn ' into a curly quote.
- Done means `bash scripts/check.sh` passes. It picks up tests/**/*.test.js and tests/**/test_*.py by itself.
