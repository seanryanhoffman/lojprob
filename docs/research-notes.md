# Research notes (18 Dec 2026)

Findings behind PROPOSAL.md, written so a fresh session can build on them without redoing the research. Everything here was checked against the real sources named, not recalled from memory.

## What Lojban already has (verified)

| Thing | What it is | Source |
| --- | --- | --- |
| `la'a` | Discursive (UI), "probably / improbably". Takes the standard strength scale. | CLL ch. 13, knowledge group |
| Strength scale | `cai`, `sai`, `ru'e`, `cu'i`, `nairu'e`, `naisai`, `naicai` (seven positions) | CLL ch. 13, section-intensity-scale |
| `ju'o` | Discursive, "certainly / uncertain / certainly not" | CLL ch. 13 |
| Attitudinals and truth | "Attitudinals make no claim ... have no truth value." `la'a`/`ju'o` are "similar to the propositional attitudes": the marked bridi is not asserted outright. | CLL ch. 13 (lines ~131 and the knowledge group) |
| Evidentials | `ja'o` I conclude, `ca'e` I define, `ba'a` I expect/experience/remember, `su'a` I generalize, `ti'e` hearsay, `ka'u` cultural knowledge, `se'o` internal experience, `za'a` I observe, `pe'i` I opine, `ru'a` I postulate, `ju'a` I state | CLL ch. 13, section-evidentials |
| `.ia` | Propositional attitude: belief / skepticism / disbelief | CLL ch. 13 |
| `cu'o` (MOI) | "event x1 has probability (n) of occurring under conditions x2"; n between 0 and 1. Its x2 gives conditional probability. Lujvo built on it use rafsi of `cunso`. | CLL ch. 18; jbovlaste |
| `lakne` | "x1 (event/state/property) is probable/likely under conditions x2" | jbovlaste |
| `cunso` | "x1 is random/fortuitous/unpredictable under conditions x2, with probability distribution x3" | jbovlaste |
| Quantifiers | `ro` all, `so'a` almost all, `so'e` most, `so'i` many, `so'o` several, `so'u` a few, `no'o` typical number; `pi` + PA for portions of a mass | CLL ch. 18 |
| Comparison prefixes | `su'o` at least, `su'e` at most, `za'u` more than, `me'i` less than, `ji'i` approximately | CLL ch. 18 |
| `roi` (ROI) | Number + `roi` = quantified tense: `paroi` once, `so'iroi` often | CLL ch. 10 |
| Experimental cmavo space | Three or more vowels (`ku'a'e`, `sau'e`, `bai'ai`) and CVV words starting with `x` | CLL ch. 4 |

## Community experimental words (jbovlaste, not official)

`mu'ei` (ROI, in camxes-beta): "in n possible worlds/alternate histories where ... is true". `cu'oi'e` (MOI): statistical odds. `lau'au` (VUhU): X / (1 + X), odds to probability. `mu'au` (VUhU): 1 − x. `pisoi'ai` / `pisoi'au`: almost surely / almost surely not. `ba'ai` (MAI): "I expect with probability ...". `lai'a` (MAI): probability suffix, now marked deprecated: "use sei PA cu'o / xoi PA cu'o instead". `pabykanpystika` (lujvo, by bairyn): Bayesian evidence with a likelihood-ratio strength place; `ni'i'e` (BAI) is its modal. `la'erlai` (lujvo): x1 has probability x2 under conditions x3. No word exists for probabilistic independence (searched "independent").

## Word-form availability

The experimental space fills fast. First picks `cu'oi`, `lau'a`, `ki'ei` (and `la'ei`, `sa'ei`, `dei'i`, `rau'e`) were all taken on the live dictionary on 18 Dec 2026, though several were free in the May 2024 sutysisku snapshot. The placeholders `lei'a`, `cu'o'e`, `jei'e`, `nu'ei` were free on the live dictionary that day.

How to check a word: the lensisku API `https://lensisku.lojban.org/api/jbovlaste/valsi/<word>/definitions` returns the entries; a word that doesn't exist returns a client error (a nonsense control word returned the same error). In cloud sessions lensisku is not reachable from the shell (the proxy refuses the host); use WebFetch on that URL. An offline snapshot (May 2024, English, 23,705 words) is in the sutysisku repo: `data/parsed-en-0.json` … `parsed-en-4.json` (dexie export; rows have `w` word, `d` definition, `n` notes, `t` type).

## Parser facts

- ilmentufa has no test corpus. tests/cll/cll_examples.json holds all 2,155 `<jbo>` examples from the CLL source (lojban/cll commit c685400, extracted by tests/cll/extract_cll.py). Standard camxes parses 1,370 of them; the rest are mostly fragments ("…"), bracket notes or deliberately bad examples.
- The Lojprob grammar is camxes.peg plus two changed lines (grammar/lojprob-vs-camxes.diff). On those 1,370, its trees are byte-identical to standard camxes, and nothing new parses.
- camxes_postproc.js needs glosser/gismu-data.js, so that file is vendored too.

## Traps found (a sentence can parse and mean the wrong thing)

1. `sei ci cu'o'e carvi` parses, but `carvi` becomes part of the `sei` comment's selbri. Needs `se'u`: `sei ci cu'o'e se'u carvi`. This is why the indicator word `lei'a` exists.
2. `do pibi cu'o klama` parses as a tanru ("you are an 80%-probable kind of goer"), not "you probably go".
3. `lo nu ... tatpi lo nu ... bilma` (no `kei`): the next sumti becomes tatpi's x2 ("tired by being sick"). Close the abstraction with `kei` when a sumti follows.
4. A tense tag directly before a sumti attaches to that sumti (`pu do klama` tags `do`), which is why a tense-like credence word was rejected.
5. `la .tuitis.` fails morphology; simple names like `la .robin.` work.
6. Claude Docs (and other rich-text editors) turn `'` into a curly `’` in plain text. Keep Lojban in code formatting.

## Probability, cognition, other languages

See the Sources section of PROPOSAL.md. Key numbers used: natural frequencies raised correct Bayesian answers from 16% to 46% (Gigerenzer & Hoffrage 1995); coarsening 888,328 forecasts into verbal categories cost accuracy (Friedman et al. 2018); Good: 1 deciban is about as finely as people can quantify belief; working memory holds about four chunks (Cowan 2001); IPCC: likely ≥ 66%, very likely ≥ 90%, virtually certain ≥ 99%; FHM 1988: complete axiomatization, NP-complete satisfiability; Halpern 1990: no complete axiomatization in general for first-order probability logic.

## Deciban arithmetic (computed)

0 = 1:1 (50%), +1 = 1.26:1 (55.7%), +3 = 2.00:1 (66.6%), +5 = 3.16:1 (76.0%), +6 = 3.98:1 (79.9%), +7 = 5.01:1 (83.4%), +10 = 10:1 (90.9%), +13 = 19.95:1 (95.2%), +17 = 50.1:1 (98.0%), +20 = 100:1 (99.0%), +30 = 1000:1 (99.9%). The Alice example: −10 + 7 = −3 dB; exact Bayes gives odds 0.501, probability 33.4%.
