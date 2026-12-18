# Review guide

For Claude's code review (`/code-review`, Code Review on GitHub) and the fresh-session review after each milestone. Keep it short.

## What failure means here
A valid Lojban sentence stops parsing or parses differently (Lojprob must be a strict superset); a Lojprob sentence parses but groups its words wrongly or has the wrong formal meaning; a new word or rule became final without Sean's OK; a number in a formal meaning or the course is arithmetically wrong.

## Always Important
- Any change to vendor/ilmentufa/ (it stays unmodified) or to the pins in tests/regression.js.
- Lojban examples whose `expect_tree` or formal meaning nobody checked against the gloss.
- Deciban arithmetic: check it by computing, not by eye.
- Anything that loosens the guardrails: `.claude/`, `scripts/check.sh`, `.github/workflows/`.

## How to report
- Back every claim with a file and line, and for Lojban, the parse tree.
- When a mistake is a pattern, list every place it occurs and suggest the test that would catch it.
- Skip lockfiles, and anything `scripts/check.sh` already checks.
- At most five nits.
