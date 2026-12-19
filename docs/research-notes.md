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

The experimental space fills fast. First picks `cu'oi`, `lau'a`, `ki'ei` (and `la'ei`, `sa'ei`, `dei'i`, `rau'e`) were all taken on the live dictionary on 18 Dec 2026, though several were free in the May 2024 sutysisku snapshot.

*Final forms (M1, approved by Sean 18 Dec 2026):* `la'a'o` (MAI), `cu'o'o`, `ja'o'o`, `ku'a'o` (MOI), replacing the placeholders `lei'a`, `cu'o'e`, `jei'e`, `nu'ei`. Pattern: an existing word plus `'o` (`la'a` probably, `cu'o` probability, `ja'o` I conclude, `ku'a` set intersection). All four were free on the live dictionary on 18 Dec 2026 (tools/data/live-check.json).

*Why the placeholders were dropped:* free, but each was one letter from an existing word in the same word class or about probability, so a mishearing would still parse and change the meaning: `lei'a`/`lai'a` (MAI, old probability suffix), `cu'o'e`/`cu'oi'e` (MOI, odds), `jei'e`/`jei'o` (MOI), `nu'ei`/`mu'ei` (possible worlds; also m/n). Almost every two-syllable experimental cmavo (CVV'V, CV'VV) fails the same test, because their CV'V and CVV neighbours are nearly all assigned; three-syllable CV'V'V forms are sparse and clean.

*Sound-alike rules* (tools/check_words.py, tested in tests/tools/): clash = taken, equal apart from apostrophes, or one letter from a cmavo in the same word class, a probability word or another Lojprob word; warning = one CLL "too similar" consonant from any other cmavo (CLL ch. 4, gismu creation: b/p/v, c/j/s/z, d/t, f/p/v, g/k/x, l/r, m/n). Remaining warning: `cu'o'o` ~ `su'o'o` (a rare experimental PA).

*Known weak spot of the 'o pattern:* dropping the final `'o` can leave valid Lojban. `ci la'a ba carvi` parses as a sumti ("three of the probably-will-rain things") and `ci cu'o` as "probability 3" (impossible, so detectable). `ja'o` and `ku'a` slips fail to parse. Both live slips are trap cases in tests/grammar/cases.json.

How to check a word: the lensisku API `https://lensisku.lojban.org/api/jbovlaste/valsi/<word>/definitions` returns the entries; a word that doesn't exist returns HTTP 404 with the body `Valsi not found`. Since 18 Dec 2026 (M1) lensisku is reachable from the cloud shell, but it refuses Python's default user agent (403): send any other User-Agent, as tools/check_words.py does. If the proxy refuses the host again, use WebFetch on that URL. Bulk data: `https://lensisku.lojban.org/api/export/cached/en/xml?positive_scores_only=false` is the full English export (34,655 entries on 18 Dec 2026, including low-scored words); without the parameter it leaves out low-scored words. tools/data/cmavo-snapshot.json keeps its single-word cmavo (1,717 words); words defined only in other languages are missing from it, which is why `--live` exists. An older offline snapshot (May 2024) is in the sutysisku repo: `data/parsed-en-0.json` … `parsed-en-4.json`.

## Parser facts

- ilmentufa has no test corpus. tests/cll/cll_examples.json holds all 2,155 `<jbo>` examples from the CLL source (lojban/cll commit c685400, extracted by tests/cll/extract_cll.py). Standard camxes parses 1,370 of them; the rest are mostly fragments ("…"), bracket notes or deliberately bad examples.
- The Lojprob grammar is camxes.peg plus two changed lines (grammar/lojprob-vs-camxes.diff). On those 1,370, its trees are byte-identical to standard camxes, and nothing new parses.
- camxes_postproc.js needs glosser/gismu-data.js, so that file is vendored too.
- camxes_postproc.js modifies the parse tree it is given. Compare raw trees (standard vs Lojprob) before postprocessing, never after.
- `node vendor/ilmentufa/run_camxes.js -p PATH` resolves PATH from vendor/ilmentufa/, so pass an absolute path: `-p "$PWD/build/lojprob.js"`.
- `PA MAI` (`ci la'a'o`) is a free modifier: it can stand after any word, and takes no `nai` (`ci la'a'o nai` fails). Opposite odds are a negative number (`ni'u ci la'a'o`).

## Traps found (a sentence can parse and mean the wrong thing)

1. `sei ci cu'o'e carvi` parses, but `carvi` becomes part of the `sei` comment's selbri. Needs `se'u`: `sei ci cu'o'e se'u carvi`. This is why the indicator word `lei'a` exists.
2. `do pibi cu'o klama` parses as a tanru ("you are an 80%-probable kind of goer"), not "you probably go".
3. `lo nu ... tatpi lo nu ... bilma` (no `kei`): the next sumti becomes tatpi's x2 ("tired by being sick"). Close the abstraction with `kei` when a sumti follows.
4. A tense tag directly before a sumti attaches to that sumti (`pu do klama` tags `do`), which is why a tense-like credence word was rejected.
5. `la .tuitis.` fails morphology; simple names like `la .robin.` work.
6. Claude Docs (and other rich-text editors) turn `'` into a curly `’` in plain text. Keep Lojban in code formatting.
7. Trap 3 also hits the new predicates' later places: in `... cu ze ja'o'o lo nu ... bilma lo nu ... na bilma` the rival becomes bilma's x2, and `fo ...` or `fi do` after an unclosed abstraction attaches inside it. Close the abstraction with `kei` before the next place.
8. An indicator covers the word before it: `mi klama lo zarci ci la'a'o` puts the +3 dB on `zarci` only. To cover the sentence, put `la'a'o` at the start.
9. Dropped final `'o` (see Word-form availability): `ci la'a ...` and `ci cu'o` are valid Lojban with other meanings.
10. Chaining `ku'a'o` (M2): the clues already counted must be ONE event in x2 (`lo nu la .alis. cu kafke gi'e tatpi kei`). Joining them with `.e` (`lo nu ... kafke kei .e lo nu ... tatpi kei`) parses, but a sumti connective splits the sentence into two separate overlap claims.
11. At the very start of a text an indicator covers everything after it, not just the first sentence (CLL ch. 13, "At the beginning of a text, indicators modify everything following them indefinitely"). Elsewhere it covers the word before it; after `.i` that is the sentence. So a passage whose first `la'a'o` is meant for the first sentence only can start with `.i` (`update-chain-three`). Decided in M3 (SPEC.md section 5): for `la'a'o` and `la'a`, a text-initial indicator covers the first sentence only, so the leading `.i` is optional.
12. `zo` is not zero (M6). Zero is `no`; `zo` quotes the next word. Writing ninety as `sozo` still parses, with the following word swallowed as a quotation: `pabi lo sozo kanro cu kafke` [trap-zo-for-zero] reads as "eighteen of the nine 'kanro'". Ninety is `sono`. Caught by reading the tree, not by the parser. Since 19 Dec, `python3 tools/lint.py` flags every trap in this list.

## Probability, cognition, other languages

See the Sources section of PROPOSAL.md. Key numbers used: natural frequencies raised correct Bayesian answers from 16% to 46% (Gigerenzer & Hoffrage 1995); coarsening 888,328 forecasts into verbal categories cost accuracy (Friedman et al. 2018); Good: 1 deciban is about as finely as people can quantify belief; working memory holds about four chunks (Cowan 2001); IPCC: likely ≥ 66%, very likely ≥ 90%, virtually certain ≥ 99%; FHM 1988: complete axiomatization, NP-complete satisfiability; Halpern 1990: no complete axiomatization in general for first-order probability logic.

## Deciban arithmetic (computed)

0 = 1:1 (50%), +1 = 1.26:1 (55.7%), +3 = 2.00:1 (66.6%), +5 = 3.16:1 (76.0%), +6 = 3.98:1 (79.9%), +7 = 5.01:1 (83.4%), +10 = 10:1 (90.9%), +13 = 19.95:1 (95.2%), +17 = 50.1:1 (98.0%), +20 = 100:1 (99.0%), +30 = 1000:1 (99.9%). The Alice example: −10 + 7 = −3 dB; exact Bayes gives odds 0.501, probability 33.4%.
