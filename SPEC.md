# Lojprob specification (v1)

Lojprob is a branch of Lojban for saying how sure you are, how strong a clue is, and how a belief changes, precisely enough to do the arithmetic while you talk. It adds four words and no grammar rules. This file says what each addition means, how it meets the rest of Lojban, and the rules for working with decibans. The exact definitions and place structures live in lexicon/lexicon.json; this file explains them and must not contradict them. The translation into logic is in semantics/RULES.md.

Every full example sentence below is followed by its id in brackets. It parses with the Lojprob parser, its parse tree was read, and the sentence is stored with that tree in tests/grammar/cases.json or corpus/corpus.json. tests/docs/docs.test.js checks that each bracketed id exists and has exactly this text.

## 1. WHAT STAYS THE SAME

*Strict superset.* Every valid Lojban sentence is valid Lojprob and means the same thing. The grammar is standard camxes with two lines changed: `la'a'o` joins word class MAI, and `cu'o'o`, `ja'o'o`, `ku'a'o` join MOI. All 1,370 examples from The Complete Lojban Language that standard camxes parses give byte-identical parse trees under Lojprob, and nothing new parses by accident (tests/regression.js).

*Two kinds of probability.* Lojprob keeps "how sure someone is" (credence) apart from "how often, or what share" (frequency), following Halpern's first-order probability logic. Frequencies stay with Lojban's own words: quantifiers such as `so'e` (most) and `ci lo pano` (3 of the 10), and `roi` (times). The four new words are all about credence.

*Existing words keep their meaning.* `la'a`, `ju'o`, the evidentials (`za'a` I observe, `ja'o` I conclude), `cu'o` and the quantifiers mean what the CLL says. The soft anchors on the `la'a` scale (section 4) are a usage guide for Lojprob speakers, not a new meaning.

## 2. DECIBANS

A belief is said as log-odds in decibans (dB): ten times the base-10 logarithm of the odds. 0 dB is even odds, +10 is 10 to 1, −10 is 1 to 10. Whole numbers are the default; decimals are allowed. Certainty is infinitely many decibans, so it can't be said with a number: use `ju'o`.

| Decibans | Odds | Probability |
| --- | --- | --- |
| 0 | 1 : 1 | 50% |
| +3 | 2 : 1 | 67% |
| +5 | 3 : 1 | 76% |
| +7 | 5 : 1 | 83% |
| +10 | 10 : 1 | 91% |
| +13 | 20 : 1 | 95% |
| +20 | 100 : 1 | 99% |
| +30 | 1,000 : 1 | 99.9% |

Negative numbers mirror the table: −3 is 1 to 2 (33%). Two anchors carry most of it: +3 doubles the odds and +10 multiplies them by ten. Converting: odds = 10^(dB/10); probability = odds / (1 + odds); dB = 10·log10(p / (1 − p)). So `n cu'o'o` and `p cu'o` say the same thing when p = 10^(n/10) / (1 + 10^(n/10)). For example, `no cu'o'o` (0 dB) equals `pimu cu'o`, a 50% chance: `lo nu ba carvi cu pimu cu'o` [cuho-percent].

The number in front of each new word is any Lojban number. It can carry a comparison prefix, which turns "equals n" into a bound: `su'o` at least, `su'e` at most, `za'u` more than, `me'i` less than, `ji'i` about. `ni'u` makes it negative and `xo` asks for it.

## 3. THE FOUR WORDS

*`la'a'o`: "I give this n decibans."* It states the speaker's degree of belief, the way `la'a` does, and makes no claim of its own: the sentence it marks is offered at those odds, not asserted. It has no places and takes no `nai`; odds against are a negative number.

`ci la'a'o ba carvi` [lahaho-sentence]: I'd give rain 2 to 1.

`ni'u ci la'a'o do na klama` [lahaho-negative]: I'd put you not coming at 1 to 2.

*`cu'o'o`: "x1 has log-odds n decibans under conditions x2, by the judgment of x3."* This is a real claim: it can be denied, questioned and nested. Left empty, x2 means "nothing beyond what the holder already knows", and x3 means the speaker in a statement and the listener in a question.

`lo nu ba carvi cu ci cu'o'o` [cuhoho-basic]: rain is 2 to 1 (by my judgment).

`lo nu ba carvi cu ci cu'o'o lo nu lo tsani cu grusi` [cuhoho-condition]: given a grey sky, rain is 2 to 1.

`lo nu ba carvi cu ci cu'o'o fi la .alis.` [cuhoho-holder-named]: Alice gives rain 2 to 1.

*`ja'o'o`: "x1 is n decibans of evidence for x2 over x3, given x4."* Learning x1 adds n to your decibans for x2 over x3. Left empty, x3 means "x2 is false" and x4 means "nothing: the clue on its own".

`lo nu la .alis. cu kafke cu ze ja'o'o lo nu la .alis. cu bilma kei lo nu la .alis. cu na bilma` [jahoho-rival]: her cough is 7 dB evidence that she's sick rather than not.

*`ku'a'o`: "x1 and x2 overlap by n decibans as evidence for x3 over x4."* Together the two clues are worth their two weights added, minus n. 0 means add both in full; a positive n means they partly repeat each other; a negative n means together they're stronger than the sum.

`lo nu la .alis. cu kafke cu ci ku'a'o lo nu la .alis. cu tatpi kei lo nu la .alis. cu bilma` [kuhaho-basic]: her cough and her tiredness overlap by 3 dB as signs she's sick.

*Whose probabilities.* `ja'o'o` and `ku'a'o` have no holder place. Their probabilities belong to the same holder an empty x3 of `cu'o'o` names: the speaker in a statement, the listener in a question.

## 4. THE LA'A SCALE

Lojban's `la'a` (probably) takes the CLL's seven-point strength scale. Lojprob gives each point a soft number, matching the IPCC's calibrated words. Bare `la'a` and `la'anai` get no number, since a bare attitudinal leaves its strength open.

| Form | About | Band (whole dB) | Matches |
| --- | --- | --- | --- |
| `la'acai` | +20 | +16 and up | virtually certain |
| `la'asai` | +10 | +7 to +15 | very likely |
| `la'aru'e` | +3 | +2 to +6 | likely |
| `la'acu'i` | 0 | −1 to +1 | about as likely as not |
| `la'anairu'e` | −3 | −6 to −2 | unlikely |
| `la'anaisai` | −10 | −15 to −7 | very unlikely |
| `la'anaicai` | −20 | −16 and below | exceptionally unlikely |
| `la'a` | above 0 | +1 and up | |
| `la'anai` | below 0 | −1 and below | |

The "about" value is what to say and what the course drills (`la'asai` is `ji'i pano la'a'o`). The band answers the reverse question, which rough word fits a number, so +7 is `la'asai` and +6 is `la'aru'e`. The band edges sit halfway between anchors on the decibel scale, at half-dB points (1.5, 6.5, 15.5), so a whole number never falls on an edge. The model checker counts a rough word as true when the belief is inside its band (semantics/RULES.md).

`la'asai ba carvi` [laha-sai-rain]: rain is very likely.

`la'anairu'e ba carvi` [laha-nai-ruhe-rain]: rain is unlikely. The parser reads it as `la'a` + `nai`, then `ru'e`, which is how the CLL's scale chart spells it.

## 5. HOW THE NEW WORDS MEET LOJBAN GRAMMAR

*Scope of `la'a'o`.* Lojban's indicator rules apply. At the start of a sentence it covers that sentence; after any other word it covers only that word.

`mi ci la'a'o klama lo zarci` [lahaho-after-sumti]: it's probably me (2 to 1) who goes to the market.

At the end of a sentence it covers only the last word, which is rarely what's meant: `mi klama lo zarci ci la'a'o` [trap-lahaho-at-end].

*Start of a text (decided M3).* The CLL's general rule is that an indicator at the very start of a text colours everything after it, because emotions don't switch off between sentences. Lojprob reads `la'a'o`, and `la'a` with its scale, at the start of a text as covering the first sentence only, like the start of any other sentence. The CLL describes `la'a` as being about "the claim of the associated bridi", and a degree of belief belongs to one claim, not to a mood. Starting with `.i` gives the same reading. In the next example the second sentence is asserted outright.

`ci la'a'o la .alis. cu bilma .i la .bob. cu bilma` [lahaho-first-sentence]

*Ranges and stacking (decided M3).* Several `la'a'o` on the same scope all hold at once, so the comparison prefixes make a range.

`su'o ci la'a'o su'e pano la'a'o ba carvi` [lahaho-range]: between 2 to 1 and 10 to 1.

Two different exact numbers on one scope contradict each other: `pa la'a'o re la'a'o ba carvi` [trap-lahaho-two-numbers]. With `cu'o'o`, a range is two claims joined with `gi'e`:

`lo nu ba carvi cu su'o ci cu'o'o gi'e su'e pano cu'o'o` [cuhoho-range]

*Rough and exact together (decided M3).* When `la'a` with a scale word and `la'a'o` cover the same thing, the exact number is the meaning and the rough word only adds emphasis. A rough word whose band doesn't contain the number is a slip, which the translator reports: `la'asai ci la'a'o ba carvi` [trap-laha-mismatch] says "very likely" but gives only 2 to 1.

`la'asai pano la'a'o ba carvi` [lahaho-with-laha]

*Negation.* `na` before `cu'o'o` denies the claim; `na` inside the abstraction negates the event.

`lo nu ba carvi cu na ci cu'o'o` [cuhoho-negated]: it's not true that rain is 2 to 1.

`lo nu do na klama cu ci cu'o'o` [cuhoho-inner-negation]: you not coming is 2 to 1.

`la'a'o` takes no `nai`. It covers a negated sentence like any other: in `ni'u ci la'a'o do na klama` [lahaho-negative] the belief is in "you don't come".

*Tense.* A tense on the `cu'o'o` sentence dates the belief; a tense inside the abstraction dates the event. A `la'a'o` belief is always held at the moment of speaking.

`lo nu ba carvi cu pu ci cu'o'o` [cuhoho-tense]: rain was 2 to 1 earlier.

`lo nu do pu klama cu ci cu'o'o` [cuhoho-inner-tense]: it's 2 to 1 that you came.

*Questions.* `xu` asks whether the claim holds. `xo` in place of the number asks for the number. A question asks the listener's belief, as `pei` asks the listener's feeling.

`xu lo nu ba carvi cu ci cu'o'o` [cuhoho-yes-no]: do you give rain 2 to 1?

`lo nu ba carvi cu xo cu'o'o` [cuhoho-question]: how many decibans do you give rain?

`xo la'a'o ba carvi` [lahaho-question]: same question, as an indicator.

*`sei` comments.* `sei ... se'u` turns a selbri into a comment on the sentence, and it works with the new predicates. Without `se'u` the rest of the sentence is swallowed into the comment: `sei ci cu'o'o carvi` [trap-sei-no-sehu]. `la'a'o` is the short, safe way.

`sei ci cu'o'o se'u carvi` [sei-cuhoho]

*Abstractions.* x1 of `cu'o'o` can be an event (`nu`) or a claim (`du'u`). The two read the same, since a belief is about whether something is so.

`lo du'u la .alis. cu bilma cu ci cu'o'o` [cuhoho-duhu]

Close an abstraction with `kei` when another place follows it. Otherwise the next sumti lands inside the abstraction:

`lo nu la .alis. cu kafke cu ze ja'o'o lo nu la .alis. cu bilma lo nu la .alis. cu na bilma` [trap-jahoho-rival-no-kei] (the rival becomes `bilma`'s x2)

`lo nu do klama cu ci cu'o'o lo nu carvi fi do` [trap-cuhoho-holder-no-kei] (`fi do` attaches to `carvi`)

*Nesting.* A `cu'o'o` claim can sit inside other sentences:

`mi jinvi lo du'u lo nu ba carvi cu ci cu'o'o` [cuhoho-nested]: I think rain is 2 to 1.

*Descriptions.* Like any selbri, `n cu'o'o` makes a description: `lo ci cu'o'o cu nu carvi` [cuhoho-description] means "the thing at 2 to 1 is rain".

*Dropped `'o`.* Without its final `'o`, `la'a'o` becomes `la'a` and `cu'o'o` becomes `cu'o`, which is still valid Lojban but means something else: `ci la'a ba carvi` [trap-dropped-o-lahao] is "three of the probably-will-rain things". Say the `'o` clearly.

## 6. RULES FOR WORKING WITH DECIBANS

*Updating on one clue.* New belief = old belief + the clue's weight. This is Bayes' rule in odds form and it's exact: if x2 is at b dB and you learn x1, which is n dB of evidence for x2 over "x2 is false", x2 is now at b + n dB.

*Updating on several clues.* Weights add exactly when each clue is weighed given the clues already counted (`ja'o'o`'s x4). Weighed on their own, clues add only if they're independent both when the hypothesis is true and when it's false. Otherwise subtract their overlap, said with `ku'a'o`. The habit the course drills is to ask "do these overlap?" before every sum.

*Overlap of three or more clues (decided M2).* Chain them. Each new clue's overlap is measured against all the clues already counted, said as one event in x2. The total is exact whatever the order, and each new clue costs one subtraction:

`lo nu la .alis. cu glare cu re ku'a'o lo nu la .alis. cu kafke gi'e tatpi kei lo nu la .alis. cu bilma` [kuhaho-chain]

Joining the counted clues with `.e` splits the sentence into two separate claims: `lo nu la .alis. cu glare cu re ku'a'o lo nu la .alis. cu kafke kei .e lo nu la .alis. cu tatpi kei lo nu la .alis. cu bilma` [trap-kuhaho-chain-e].

*A full update, said aloud.* Start at −10. Add +7 for the cough and +4 for tiredness, then subtract their 3 dB overlap: −2 dB (39%).

`ni'u pano la'a'o la .alis. cu bilma .i lo nu la .alis. cu kafke cu ze ja'o'o lo nu la .alis. cu bilma .i lo nu la .alis. cu tatpi cu vo ja'o'o lo nu la .alis. cu bilma .i lo nu la .alis. cu kafke cu ci ku'a'o lo nu la .alis. cu tatpi kei lo nu la .alis. cu bilma .i ja'o ni'u re la'a'o la .alis. cu bilma` [update-chain]

Then the fever: +6, overlapping the cough and tiredness by 2, gives +2 dB (61%).

`.i ni'u re la'a'o la .alis. cu bilma .i lo nu la .alis. cu glare cu xa ja'o'o lo nu la .alis. cu bilma .i lo nu la .alis. cu glare cu re ku'a'o lo nu la .alis. cu kafke gi'e tatpi kei lo nu la .alis. cu bilma .i ja'o re la'a'o la .alis. cu bilma` [update-chain-three]

*Conditioning.* `cu'o'o`'s x2 states a belief under a supposition ("if it rains"); `ja'o'o`'s x4 states a clue's weight given other facts. Both are ordinary conditional probability.

*A rival other than "false".* With x3 of `ja'o'o` filled, the weight moves the odds of x2 against x3, not the odds of x2 against everything else.

*From a statistic to a belief.* Lojprob has no automatic rule turning a frequency into a credence. When you reason from "almost all birds fly" to "Robin very probably flies", mark the step as your own conclusion with `ja'o`.

## 7. FORMAL MEANING, IN BRIEF

Sentences translate into Halpern's combined first-order probability logic (semantics/RULES.md has the exact rules). In outline:

| Lojprob | Formal meaning |
| --- | --- |
| `n la'a'o` covering φ | an attitude, not asserted: speaker's dB(φ) = n now |
| `la'a` + scale covering φ | an attitude: speaker's dB(φ) is in the band |
| x1 `n cu'o'o` x2 x3 | dB[x3](x1 given x2) = n, a claim |
| x1 `n ja'o'o` x2 x3 x4 | 10·log10(P(x1 given x2 and x4) / P(x1 given x3 and x4)) = n |
| x1 `n ku'a'o` x2 x3 x4 | W(x1) + W(x2) − W(x1 and x2) = n |
| `so'e lo cipni cu vofli` [quant-most] | a statistic: more than half of the birds fly |

A comparison prefix turns "= n" into "≥ n" and so on. Each such claim is a linear inequality between probabilities: "rain is at least +5 dB" is P(rain) − 3.16 × P(no rain) ≥ 0. That keeps the core inside the Fagin–Halpern–Megiddo logic, which has a complete set of axioms and an NP-complete satisfiability test. Sentences with quantifiers are checked on small finite models.

## 8. DECISIONS ON THE OPEN QUESTIONS

The proposal left these open. "Sean" means he decided. "Claude (delegated)" means Claude took its recommended option after Sean, on 18 Dec 2026, asked it to finish the remaining milestones without stopping for approval. He can revisit any of them.

| Question | Decision | Decided by |
| --- | --- | --- |
| Final forms of the four words | `la'a'o`, `cu'o'o`, `ja'o'o`, `ku'a'o` | Sean (M1) |
| Whose belief an empty x3 of `cu'o'o` means | The speaker in a statement, the listener in a question, at the time the tense points to | Sean (M2) |
| Overlap of three or more clues | Chain: each new clue against all clues already counted, as one event | Sean (M2) |
| Bare `la'a` and `la'anai` | Above / below 0 dB, no number | Sean (M2) |
| Ranges | Stacked `la'a'o` with `su'o` / `su'e`; for `cu'o'o`, two claims joined with `gi'e` | Claude (delegated, M3); kept by Sean, 19 Dec |
| `la'a'o` at the start of a text | Covers the first sentence only | Claude (delegated, M3); kept by Sean, 19 Dec |
| Rough word and exact number together | The exact number is the meaning; a mismatch is a slip | Claude (delegated, M3); kept by Sean, 19 Dec |
| Bands for the rough words | Edges halfway between anchors: 1.5, 6.5, 15.5 dB | Claude (delegated, M3); kept by Sean, 19 Dec |
| Number thresholds for `so'a`, `so'i`, `so'u` | Left vague, as in Lojban; `so'e` stays "more than half" | Claude (delegated, M3); kept by Sean, 19 Dec |
| camxes-beta's `mu'ei` (in n possible worlds) | Not in v1; Lojprob stays based on standard camxes | Claude (delegated, M3); kept by Sean, 19 Dec |
| Translator language and model checker | Python (standard library), small finite models | Claude (M4) |

## 9. KNOWN TRAPS

Each of these parses but means something other than what the speaker probably intended. All are recorded as trap sentences with their trees, and explained in docs/research-notes.md: a missing `se'u` after `sei`, a missing `kei` before the next place, a tense tag right before a sumti, `la'a'o` at the end of a sentence, a dropped final `'o`, two exact numbers on one claim, and `.e` between counted clues.
