# Lojprob proposal

Approved by Sean on 18 Dec 2026 (exported from the Claude Doc [Lojprob proposal](https://claude.ai/artifact/8mQiyBP9mMt9eWfHFoxBis)).

> **Final word forms (M1, approved by Sean on 18 Dec 2026).** This record keeps the placeholders as approved; read them as the final forms: `lei'a` → `la'a'o`, `cu'o'e` → `cu'o'o`, `jei'e` → `ja'o'o`, `nu'ei` → `ku'a'o`. Each placeholder turned out to be one letter from an existing word in its class or about probability (docs/research-notes.md, Word-form availability). Every example below parses with the final forms (tests/prototype/proposal_examples.json).

Lojprob adds four words to Lojban and no grammar rules. With them you can give an exact degree of belief, say how strong a piece of evidence is, say how much two clues overlap, and update a belief by adding whole numbers. Everything else builds on words Lojban already has. Settled with you on 18 Dec: strict superset, credence and frequency kept apart, decibans as the exact number, `la'a` as the rough scale, an indicator word plus a predicate word, and a new repo built by Claude Code. The four word forms are placeholders until you approve them.

## THE APPROACH

*Two kinds of probability*

Lojprob keeps “how sure someone is” apart from “how often, or what share”. Halpern’s first-order probability logic draws the same line: statistics put probability on the things counted, beliefs put it on possible worlds ([Halpern 1990](https://ijcai.org/proceedings/1989/220)). Lojban already covers counting with quantifiers: `so'e` (most), `ci lo pano` (3 of the 10), `so'iroi` (often). Lojprob adds the belief side.

Counts like `ci lo pano` are worth keeping in front: the same Bayesian problem stated as counts raised correct answers from 16% to 46% ([Gigerenzer & Hoffrage 1995](https://pmc.ncbi.nlm.nih.gov/articles/PMC4475789)). The course will teach updating with counts as well as decibans.

*Decibans as the exact number*

An exact belief is said as log-odds in decibans: 10 times the base-10 log of the odds, as a whole number. 0 is even odds, +10 is 10 to 1, −10 is 1 to 10. Bayes’ rule in odds form becomes addition: new belief = old belief + weight of the evidence.

Four reasons for decibans. Adding is easier than multiplying while you talk. Good, who invented the unit with Turing at Bletchley Park, held that 1 deciban is about the finest change in belief a person can judge ([Hartley unit](<https://en.wikipedia.org/wiki/Hartley_(unit)>), [Turing](https://arxiv.org/pdf/1505.04714)). People’s probability distortions are straight lines on a log-odds scale, so it matches how minds already store probability ([Zhang & Maloney 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3261445)). And reasoning aloud holds three numbers (before, clue, after), inside the roughly four-item limit of working memory ([Cowan 2001](https://pubmed.ncbi.nlm.nih.gov/11515286/)); each is one or two syllables in Lojban.

*Rough by default, exact when needed*

Everyday speech uses `la'a` (probably) with Lojban’s existing strength suffixes. Lojprob gives them soft number anchors: `la'aru'e` about +3 (67%), `la'asai` about +10 (91%), `la'acai` about +20 (99%), `la'acu'i` 0 (50/50), and the `nai` forms mirror them. These match the IPCC’s calibrated words likely (66% or more), very likely (90%) and virtually certain (99%).

Pairing words with numbers matters: readers misread the IPCC’s words alone and did much better with numbers beside them ([Budescu et al.](https://www.ipcc.ch/site/assets/uploads/2016/02/Budescu_IPCC_Communication_Meeting_OSLO_February_2016.pdf)). Keeping the exact form one step away matters too: rounding 888,328 forecasts into verbal categories cost accuracy ([Friedman et al. 2018](https://www.hks.harvard.edu/publications/value-precision-probability-assessment-evidence-large-scale-geopolitical-forecasting)). The anchors are a usage guide, not a new meaning, so `la'a` still means what it means in Lojban.

*Formal meaning*

Sentences translate into Halpern’s combined logic. An exact claim with a comparison prefix becomes a linear inequality: `su'omu cu'o'e` (at least +5) on rain means P(rain) − 3.16 × P(no rain) ≥ 0. That places the core in the Fagin–Halpern–Megiddo logic, which has a complete set of axioms and an NP-complete satisfiability test, no harder than plain propositional logic ([FHM 1988](https://lics.siglog.org/1988/FaginHalpernMegiddo-Alogicforreasoninga.html)). Full first-order probability logic can’t be completely axiomatized, so first-order sentences are checked on small finite models.

Indicators (`la'a`, `lei'a`) record the speaker’s stated belief. Like Lojban’s attitudinals they make no claim of their own, and, as the CLL says of `la'a`, the sentence they mark is offered as likely rather than asserted outright ([CLL ch. 13](https://github.com/lojban/cll/blob/master/chapters/13.xml)). Predicates (`cu'o'e`, `jei'e`) make claims that can be denied, questioned and nested inside other sentences.

*What other languages teach*

Esperanto froze its founding grammar in 1905 so that change could only add ([Boulogne Declaration](https://pages.ucsd.edu/%7Edkjordan/eo/teko/BulonjaDeklaracio.html)); the 1907 Ido reform split the community instead ([Ido](https://www.wikipedia.com/wiki/Ido)). Lojban’s own big meaning change, xorlo (2004), left the CLL out of date and learners redirected to a correction page ([xorlo](https://mw-live.lojban.org/papri/xorlo)). Ithkuil chases maximal precision, and nobody speaks it fluently, its creator included ([Ithkuil](https://en.wikiversity.org/wiki/Ithkuil)). Toki Pona shows a small core is quick to learn ([Toki Pona](https://en.wikipedia.org/wiki/Toki_Pona)). So: add, never change; keep precision optional; keep the addition small.

## WHAT CHANGES COMPARED WITH LOJBAN

*What stays exactly as it is*

`la'a` and its strength suffixes (now with soft anchors), `ju'o` (certainly), the evidentials such as `za'a` (I observe) and `ja'o` (I conclude), the quantifiers, `roi` (times), and `cu'o`. `cu'o` already gives conditional probability through its second place, “under conditions x2” ([CLL ch. 18](https://github.com/lojban/cll/blob/master/chapters/18.xml)). Percent stays sayable with `cu'o`, and odds with the experimental `cu'oi'e`.

*Four new words*

| Placeholder | Word class | Meaning and places |
| --- | --- | --- |
| `n lei'a` | MAI (sits where an indicator sits, behaves like `la'a`) | I give this n decibans. Scope follows the attitudinal rules: at the start it covers the sentence, after a word it covers that word. |
| `n cu'o'e` | MOI (number into predicate, like `cu'o`) | x1 (event or claim) has log-odds n decibans under conditions x2, for holder x3 (default: the speaker, now). |
| `n jei'e` | MOI | x1 (evidence) is n decibans of evidence for x2 (hypothesis) over x3 (rival; default: x2 is false), given background x4. |
| `n nu'ei` | MOI | x1 and x2 (two pieces of evidence) overlap by n decibans as evidence for x3 (hypothesis) over x4 (rival). Together they’re worth their two weights added, minus n. 0 means add them in full; a negative n means they strengthen each other. |

The number in front can carry Lojban’s comparison prefixes: `su'o` (at least), `su'e` (at most), `za'u` (more than), `me'i` (less than), `ji'i` (about), and `xo` to ask.

*No new grammar rules*

All four words join word classes Lojban already has, so the grammar change is two lines in camxes.peg. On the prototype, all 1,370 CLL examples that standard camxes parses give byte-identical parse trees, and nothing new parses by accident. MAI’s usual job is ordinals like `pamai` (firstly); `lei'a` borrows its slot, not its meaning.

## DECIBAN CHEAT SHEET

Two anchors carry most of it: +3 doubles the odds, +10 multiplies them by 10. Negative numbers mirror the table (−3 is 1 to 2, 33%).

| Decibans | Odds | Probability | Rough word |
| --- | --- | --- | --- |
| 0 | 1 : 1 | 50% | `la'acu'i` |
| +3 | 2 : 1 | 67% | `la'aru'e` |
| +5 | 3 : 1 | 76% |  |
| +7 | 5 : 1 | 83% |  |
| +10 | 10 : 1 | 91% | `la'asai` |
| +13 | 20 : 1 | 95% |  |
| +20 | 100 : 1 | 99% | `la'acai` |
| +30 | 1,000 : 1 | 99.9% |  |

Values computed exactly and rounded; +3 is 1.995 : 1 and +5 is 3.16 : 1.

## EXAMPLES

Every sentence below was parsed: “Lojban” rows by standard camxes (and identically by the prototype), “Lojprob” rows by the prototype only. I also read each parse tree to confirm it groups the words as the gloss says.

| Sentence | Parser | Word by word | English | Formal meaning |
| --- | --- | --- | --- | --- |
| `la'asai ba carvi` | Lojban | probably-strong / will / rain | It’ll very probably rain. | speaker’s belief in rain: strong, anchor about +10 dB |
| `so'e lo cipni cu vofli` | Lojban | most-of / birds / fly | Most birds fly. | share of birds that fly > 1/2 (a statistic, not a belief) |
| `ci lo pano prenu cu bilma` | Lojban | three-of / the ten people / are sick | Three of the ten people are sick. | exactly 3 of the 10 are sick (a count) |
| `lo nu do klama cu pibi cu'o lo nu carvi` | Lojban | you coming / has probability .8 / given rain | If it rains, there’s an 80% chance you’ll come. | P(you come, given rain) = 0.8 |
| `ci lei'a ba carvi` | Lojprob | +3 dB / will / rain | I’d give rain 2 to 1. | speaker’s belief in rain = +3 dB (67%) |
| `lo nu ba carvi cu su'omu cu'o'e` | Lojprob | rain later / is at least +5 dB | Rain is at least 3 to 1. | P(rain) − 3.16 × P(no rain) ≥ 0 |
| `lo nu do klama cu ni'uci cu'o'e lo nu carvi` | Lojprob | you coming / is −3 dB / given rain | If it rains, it’s 1 to 2 against you coming. | belief in you coming, given rain = −3 dB (33%) |
| `lo nu ba carvi cu xo cu'o'e fi do` | Lojprob | rain later / is how-many dB / holder: you | How many decibans do you give rain? | asks for n where your belief in rain = n dB |
| `lo nu la .alis. cu kafke cu ze jei'e lo nu la .alis. cu bilma` | Lojprob | Alice coughing / is +7 dB evidence / for Alice being sick | Alice coughing is 7 dB evidence that she’s sick. | 10 log10 of P(cough, given sick) over P(cough, given not sick) = +7 (about 5 to 1) |
| `lo nu la .alis. cu kafke cu ci nu'ei lo nu la .alis. cu tatpi kei lo nu la .alis. cu bilma` | Lojprob | Alice coughing / overlaps by 3 dB / with Alice being tired / as evidence for Alice being sick | Her cough and her tiredness overlap by 3 dB as signs she’s sick. | w(cough) + w(tired) − w(cough and tired) = 3, so +7 and +4 together give +8, not +11 |
| `ni'u pano lei'a la .alis. cu bilma .i ku'i za'a la .alis. cu kafke .i ja'o ni'uci lei'a la .alis. cu bilma` | Lojprob | −10 dB / Alice is sick. / But I-see / Alice coughs. / I-conclude / −3 dB / Alice is sick. | I’d put Alice being sick at 1 in 11. But I see her coughing, so now I’d say 1 to 2. | before −10, clue +7, after −3 dB (exact Bayes gives 33.4%) |
| `so'a lo cipni cu vofli .i la .robin. cu cipni .i ja'o la'asai la .robin. cu vofli` | Lojban | almost-all / birds / fly. / Robin / is a bird. / I-conclude / very-probably / Robin / flies. | Almost all birds fly. Robin is a bird. So Robin very probably flies. | a statistic about birds becomes a belief about one bird (direct inference) |

## RISKS AND WEAK SPOTS

*Correlated clues: handled, with one habit to learn*

Adding one clue’s weight is exact Bayes. Several clues add only if each is independent of the others, both when the hypothesis is true and when it’s false; correlated clues get counted twice. The fourth word fixes this: say how much two clues overlap, then subtract it. Its long form is the background place of the evidence word: a clue’s weight given the clues you already counted. What no word can do is make you ask, so the course drills the question “do these overlap?” before every sum.

*Decibans are unfamiliar*

Learners must memorize an anchor table of about eight rows. Drills in the course carry that cost, and percent and odds stay available for anyone who’d rather use them.

*A sentence can parse and still mean the wrong thing*

`sei ci cu'o'e carvi` parses, but `carvi` becomes part of the side comment; the intended form is `sei ci cu'o'e se'u carvi`. This is why the indicator word exists, and why the check script will compare each corpus sentence’s formal meaning with its intended meaning, not just parse it.

*The word forms may get taken*

The experimental word space fills fast: my first picks `cu'oi`, `lau'a` and `ki'ei` all turned out to have been claimed in the dictionary since 2024. The four placeholders were free when I checked today. Final names need a live dictionary check and a check that they don’t sound like existing words.

*Some Lojbanists may object to borrowing MAI*

The community tried probability words in MAI before (`ba'ai`, `lai'a`), and `lai'a` is now marked deprecated in favour of `sei PA cu'o`. Lojprob is its own branch, so this is a reception risk, not a technical one.

*Indicator meaning is a judgment call*

Whether “probably” sentences have truth conditions is still argued in semantics ([Yalcin 2007](https://philarchive.org/archive/YALEM)). Treating `lei'a` like an attitudinal follows Lojban’s own rules, and `cu'o'e` covers the cases where you need a real claim.

*Soft anchors only bind Lojprob speakers*

Someone who knows only Lojban will read `la'asai` vaguely. That’s by design, since the anchors don’t change Lojban.

## OPEN QUESTIONS

These get settled during the spec; the ones marked “yours” come back to you before anything is final.

| Question | My lean | Who decides |
| --- | --- | --- |
| Final forms of the four words | Pick from a live dictionary check, avoiding sound-alikes | Yours |
| Ranges such as “between +3 and +10” | Two bounded claims (`su'o ci` and `su'e pano`) before inventing a range form | Yours |
| Whose belief `cu'o'e` means when x3 is empty | The speaker, now | Yours |
| Number thresholds for `so'a`, `so'i`, `so'u` | Leave vague as in Lojban; `so'e` stays “more than half” | Yours |
| Overlap among three or more clues | Chain them: each new clue’s overlap is with all the clues already counted | Yours |
| Adopt camxes-beta’s `mu'ei` (in n possible worlds) | No for v1; base on standard camxes as your brief says | Yours |
| Translator language and model checker | Python, checking sentences on small finite models; ProbLog export later | Mine |

## AFTER YOUR OK

I create the private repo seanryanhoffman/lojprob with your standard setup (copied from area-42, with check.sh tailored to this project). Then I commit this proposal, the research notes, the prototype grammar and the CLL corpus script, and write PLAN.md and PROGRESS.md. Each milestone runs in a fresh Claude Code session and ends with check.sh passing and a review by a second fresh session.

| Milestone | Delivers | Needs you |
| --- | --- | --- |
| M1 Grammar | lojprob.peg and parser, CLL regression test (identical trees), dictionary-availability check for new words | Approve final word forms |
| M2 Lexicon | lexicon.json with every new word, definitions and places, in a course-importable shape | Approve definitions |
| M3 Spec | SPEC.md in plain language: every addition, its formal meaning, how it meets existing grammar | Review |
| M4 Semantics | Translation rules plus a Python translator for the core subset, tested on the corpus | No |
| M5 Corpus | 100+ sentences (everyday, reasoning aloud, updating), each with gloss, English and formal meaning, plus ungrammatical cases | Spot-check |
| M6 Learner’s intro | A short course for someone who knows basic Lojban | Review |
| M7 Wrap-up | Open questions, weak spots, next steps; check.sh runs everything | No |

Licences fit: ilmentufa is MIT, and the CLL text carries a licence its repo describes as equivalent to CC-BY-SA, so the CLL test corpus keeps attribution and that licence ([CLL LICENSE](https://github.com/lojban/cll/blob/master/LICENSE)).

## SOURCES

*Lojban*

[The Complete Lojban Language source](https://github.com/lojban/cll): ch. 4 (experimental word forms), ch. 10 (`roi`), ch. 13 (attitudinals, strength scale, evidentials, `la'a`, `ju'o`), ch. 18 (`cu'o`, quantifiers, comparison prefixes). [ilmentufa](https://github.com/lojban/ilmentufa): camxes.peg, camxes.js, camxes-beta.peg (`mu'ei`). Dictionary entries via lensisku: [`cu'o`](https://lensisku.lojban.org/api/jbovlaste/valsi/cu'o/definitions), [`lakne`](https://lensisku.lojban.org/api/jbovlaste/valsi/lakne/definitions), [`cunso`](https://lensisku.lojban.org/api/jbovlaste/valsi/cunso/definitions), [`mu'ei`](https://lensisku.lojban.org/api/jbovlaste/valsi/mu'ei/definitions), [`cu'oi'e`](https://lensisku.lojban.org/api/jbovlaste/valsi/cu'oi'e/definitions), [`lai'a`](https://lensisku.lojban.org/api/jbovlaste/valsi/lai'a/definitions), [`ba'ai`](https://lensisku.lojban.org/api/jbovlaste/valsi/ba'ai/definitions), [`pabykanpystika`](https://lensisku.lojban.org/api/jbovlaste/valsi/pabykanpystika/definitions). Word-availability snapshot: [sutysisku dictionary data](https://github.com/La-Lojban/sutysisku) (May 2024), cross-checked live on lensisku.

*Probability and logic*

[Halpern, An analysis of first-order logics of probability (1990)](https://ijcai.org/proceedings/1989/220). [Fagin, Halpern & Megiddo, A logic for reasoning about probabilities (1988)](https://lics.siglog.org/1988/FaginHalpernMegiddo-Alogicforreasoninga.html). [Halpern & Pucella, A logic for reasoning about evidence (2006)](https://www.cs.cornell.edu/home/halpern/papers/evidence.pdf). [Turing, The applications of probability to cryptography](https://arxiv.org/pdf/1505.04714). [Hartley (unit), on the deciban](<https://en.wikipedia.org/wiki/Hartley_(unit)>). [Yalcin, Epistemic modals (2007)](https://philarchive.org/archive/YALEM). [Generalized quantifiers, Stanford Encyclopedia](https://plato.stanford.edu/archives/win2006/entries/generalized-quantifiers/). [ProbLog (De Raedt et al. 2007)](https://ijcai.org/proceedings/2007/396).

*What people can compute*

[Zhang & Maloney, Ubiquitous log odds (2012)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3261445). [Gigerenzer & Hoffrage, natural frequencies, reviewed 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4475789). [Friedman et al., The value of precision in probability assessment (2018)](https://www.hks.harvard.edu/publications/value-precision-probability-assessment-evidence-large-scale-geopolitical-forecasting). [Budescu, IPCC uncertainty language (2016)](https://www.ipcc.ch/site/assets/uploads/2016/02/Budescu_IPCC_Communication_Meeting_OSLO_February_2016.pdf). [Cowan, The magical number 4 (2001)](https://pubmed.ncbi.nlm.nih.gov/11515286/).

*Other languages*

[Boulogne Declaration (Esperanto, 1905)](https://pages.ucsd.edu/%7Edkjordan/eo/teko/BulonjaDeklaracio.html). [Ido](https://www.wikipedia.com/wiki/Ido). [How to use xorlo](https://mw-live.lojban.org/papri/xorlo). [Ithkuil](https://en.wikiversity.org/wiki/Ithkuil). [Toki Pona](https://en.wikipedia.org/wiki/Toki_Pona).
