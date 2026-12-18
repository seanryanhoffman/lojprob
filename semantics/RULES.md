# Lojprob translation rules

How semantics/translate.py turns a Lojprob sentence into formulas, and how semantics/model.py decides whether they're true. SPEC.md says what the words mean in plain language; this file is the exact version for the core subset. Definitions of the words themselves live in lexicon/lexicon.json, and the rough-word bands come from there too.

## 1. FOUNDATION

The target is Halpern's combined first-order probability logic, which has two kinds of probability. Credence puts a probability on possible worlds: dB[h], P[h], W[h], OV[h] below are one holder's measure over worlds. Frequency counts things in one world, and is written with quantifiers (MOST x ∈ ...) and frequency operators (MANY TIMES: ...). Lojprob's four words are all credence. Lojban's quantifiers and `roi` are frequency, and the translator never turns one kind into the other.

A claim about a number of decibans with a comparison becomes a linear inequality between probabilities:

dB[h](φ | ψ) op n  ⇔  P[h](φ ∧ ψ) − 10^(n/10) · P[h](¬φ ∧ ψ) op 0

so the probability core sits in the Fagin–Halpern–Megiddo logic (complete axioms, NP-complete satisfiability). `python3 semantics/translate.py --linear "..."` prints this form. ≈ (`ji'i`) has no exact linear form, and the model checker reads it with a tolerance.

## 2. OUTPUT

The translator reads the camxes parse tree in JCN mode, the tree recorded as `expect_tree` in the test files, so it works on exactly the grouping a person checked. Its output is one line per clause:

| Line | Meaning |
| --- | --- |
| ASSERT φ | the speaker asserts φ |
| ATT φ | the speaker states an attitude, a belief given by `la'a'o` or `la'a`; φ itself is not asserted |
| EVID k: φ | the speaker marks φ with evidential k: observe (`za'a`), conclude (`ja'o`), opine (`pe'i`) and so on |
| ASK φ | a question; "= ?" marks the number asked for |

An ATT line on a word rather than a sentence ends with {focus: X}, naming the sumti or selbri the indicator follows.

## 3. FORMULAS

*Terms.* `mi` is speaker, `do` is listener, `la .alis.` is alis, and other pro-sumti keep their Lojban form. `lo zarci` stays "lo zarci", a plural reference as in xorlo. `lo pano prenu` is "lo[10] prenu". `lo nu ...` and `lo du'u ...` are abstractions, written [φ] when they're an argument.

*Atoms.* selbri(x1, x2, ...), with trailing empty places dropped and inner empty places written "_": bilma(alis), carvi, klama(speaker, lo zarci).

*Connectives.* `na` gives ¬. Afterthought `gi'e` gives ∧, with the shared x1. `.i` and `.ije` separate clauses. Tense `pu`, `ca`, `ba` on a plain selbri gives PAST, NOW, FUT.

*Quantified sumti.* With one quantified sumti, the bridi becomes Q x ∈ D: body. `so'e` is MOST (more than half). A number n is EXACTLY n; with `su'o`, `su'e`, `za'u`, `me'i` it's AT-LEAST, AT-MOST, MORE-THAN, FEWER-THAN. `ro` is ALL. `so'a`, `so'i`, `so'o`, `so'u` are ALMOST-ALL, MANY, SEVERAL, FEW and stay vague (SPEC.md section 8), so the checker leaves them undecided.

*Frequency.* A number + `roi` on the selbri gives Q TIMES: φ, as in MANY TIMES: klama(speaker, lo zarci).

*Probability terms.* With h the holder and t the belief time:

| Lojprob | Formula | Defined as |
| --- | --- | --- |
| x1 `n cu'o'o` x2 x3 | dB[h](x1 \| x2) op n | 10·log10(P[h](x1 \| x2) / P[h](¬x1 \| x2)) |
| x1 `p cu'o` x2 | P[h](x1 \| x2) op p | the probability itself |
| x1 `n ja'o'o` x2 x3 x4 | W[h](x1 ⇒ x2 vs x3 \| x4) op n | 10·log10(P[h](x1 \| x2 ∧ x4) / P[h](x1 \| x3 ∧ x4)); x3 defaults to ¬x2 |
| x1 `n ku'a'o` x2 x3 x4 | OV[h](x1, x2 ⇒ x3 vs x4) op n | W(x1) + W(x2) − W(x1 ∧ x2), each W for x3 vs x4 |

Empty places are left out of the formula: no condition, the rival ¬H, no background.

*Holder and time.* The holder is the named x3 of `cu'o'o` (`fi la .alis.`). Otherwise it's speaker, or listener when the sentence is a question (`xu`, or `xo` as the number). A tense inside the abstraction dates the event; a tense on the probability selbri dates the belief:

`lo nu ba carvi cu pu ci cu'o'o` [cuhoho-tense] gives ASSERT dB[speaker@past](FUT carvi) = 3.


*Comparison.* No prefix is "=", `su'o` "≥", `su'e` "≤", `za'u` ">", `me'i` "<", `ji'i` "≈", and `xo` makes the number "?".

## 4. SENTENCE RULES

1. Split the text at `.i`. Each sentence is the indicators before it plus one bridi.
2. `n la'a'o` on the sentence gives ATT dB[speaker](φ) op n, and φ is not asserted. Several of them all hold (a range). Two different "=" numbers are a slip, which the translator reports and does not translate.
3. `la'a` + scale on the sentence gives ATT dB[speaker](φ) ∈ band, with the band read from the lexicon. With an exact `la'a'o` on the same sentence, the rough word adds only emphasis and is dropped. If the number lies outside the rough word's band, that's a slip.
4. `xo la'a'o` gives ASK dB[listener](φ) = ?, the same question as x1 `xo cu'o'o`.
5. `xu` gives ASK φ, with listener as the default holder inside φ.
6. `ju'o` gives ASSERT φ plus ATT dB[speaker](φ) = ∞.
7. An evidential gives EVID k: φ, and φ is still asserted unless rule 2 or 3 applies. `ku'i` and `ji'a` add no truth-conditional content and are dropped.
8. Start of a text: `la'a`, `la'a'o` and `xu` cover the first sentence only (SPEC.md section 5). An evidential there colours every sentence of the text, as the CLL says of text-initial indicators; after a leading `.i` it covers the first sentence only.
9. An indicator after a sumti or selbri gives the same ATT, ending with {focus: X}.
10. `n cu'o` with n outside 0 to 1 is a slip: most likely `cu'o'o` with its `'o` dropped.

## 5. EXAMPLES

`ci la'a'o ba carvi` [lahaho-sentence] gives ATT dB[speaker](FUT carvi) = 3.

`lo nu do klama cu ci cu'o'o lo nu carvi kei fi do` [cuhoho-condition-holder] gives ASSERT dB[listener](klama(listener) | carvi) = 3.

`lo nu la .alis. cu kafke cu ze ja'o'o lo nu la .alis. cu bilma kei fo lo nu la .alis. cu tatpi` [jahoho-background] gives ASSERT W[speaker](kafke(alis) ⇒ bilma(alis) | tatpi(alis)) = 7.

`lo nu la .alis. cu glare cu re ku'a'o lo nu la .alis. cu kafke gi'e tatpi kei lo nu la .alis. cu bilma` [kuhaho-chain] gives ASSERT OV[speaker](glare(alis), kafke(alis) ∧ tatpi(alis) ⇒ bilma(alis)) = 2.

`so'e lo cipni cu vofli` [quant-most] gives ASSERT MOST x ∈ lo cipni: vofli(x).

`lo nu ba carvi cu na ci cu'o'o` [cuhoho-negated] gives ASSERT ¬(dB[speaker](FUT carvi) = 3), linear form ¬(P[speaker](FUT carvi) − 1.995·P[speaker](¬FUT carvi) = 0).

Every corpus sentence (corpus/corpus.json) records its translation in its `formal` field, and tests/semantics/test_translate.py checks the translator still gives exactly that.

## 6. THE MODEL CHECKER

A model has worlds, each with the atomic facts true there and predicate extensions for quantifiers, an actual world, and one probability measure per holder (keys such as speaker, listener, speaker@past). semantics/model.py evaluates each clause:

| Clause | Evaluated |
| --- | --- |
| ASSERT φ | φ in the actual world; probability claims inside φ use the holder's measure |
| ATT φ | φ against the speaker's measure |
| EVID, ASK | not evaluated (no truth value) |

"= n" for a whole number of decibans is true when the exact value rounds to n (within 0.5 dB), since whole numbers are the default and are rounded. A decimal must match within 0.05 dB, and a probability within 0.005. "≈ n" allows max(1, 0.2·|n|) dB. Bands are strict: lo < dB < hi. Vague quantifiers, questions and conditions of probability 0 are left undecided.

The test builds a model for Alice: sick at −10 dB; cough and tiredness with likelihoods chosen to give weights of 7 and 4 dB and an overlap of 3 dB. Every clause of the update chain checks true, and the exact posterior given both clues is −2.0 dB, matching −10 + 7 + 4 − 3.

## 7. OUTSIDE THE CORE

The translator raises Unsupported, naming the construction, for: tanru (two brivla in one selbri), descriptions made from a probability word (`lo ci cu'o'o`), `sei` comments, more than one quantified sumti in a bridi, abstractions other than `nu` and `du'u`, non-logical connectives, and indicators other than `la'a`, `ju'o`, `xu`, `ku'i`, `ji'a` and the evidentials. A corpus sentence outside the core would be marked `"translator": false` with an empty formal meaning, and the test then checks that the translator refuses it; all 111 good corpus sentences are inside the core.
