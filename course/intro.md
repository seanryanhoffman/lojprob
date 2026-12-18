# Lojprob for Lojban speakers

Lojprob is Lojban with four extra words for saying how sure you are, how strong a clue is, and how much two clues overlap. Every Lojban sentence still means what it meant. This course assumes you know basic Lojban: bridi and places, `lo nu`, attitudinals such as `.ui`, and numbers. Six short lessons, each ending in drills; the answers follow the drills. The same lessons, with ids a learning app can import, are in course/course.json.

The one idea behind all of it: measure belief in decibans (dB). Zero is even odds. Each +10 multiplies the odds by 10. Evidence is measured the same way, so updating a belief is adding whole numbers.

## Lesson 1: The anchor table

Lojban already has `la'a`, "probably", and the strength suffixes `cai`, `sai`, `ru'e`, `cu'i` and `nai`. Lojprob keeps their meaning and gives each a number to aim at. Learn these rows; everything else builds on them.

| Rough word | About | Odds | Chance | Covers |
| --- | --- | --- | --- | --- |
| `la'acai` | +20 dB | 100 to 1 | 99% | above +15.5 |
| `la'asai` | +10 dB | 10 to 1 | 91% | +6.5 to +15.5 |
| `la'aru'e` | +3 dB | 2 to 1 | 67% | +1.5 to +6.5 |
| `la'acu'i` | 0 dB | 1 to 1 | 50% | −1.5 to +1.5 |
| `la'anairu'e` | −3 dB | 1 to 2 | 33% | −6.5 to −1.5 |
| `la'anaisai` | −10 dB | 1 to 10 | 9% | −15.5 to −6.5 |
| `la'anaicai` | −20 dB | 1 to 100 | 1% | below −15.5 |

Bare `la'a` just means above 0 dB (more likely than not), and bare `la'anai` below 0 dB. Two facts carry the whole table: +3 doubles the odds, and +10 multiplies them by ten. So +13 is 20 to 1, +6 is 4 to 1, and negative numbers mirror positive ones.

The rough word goes where any attitudinal goes. At the start of a sentence it covers the whole claim:

`la'asai ba carvi` [rain-very-likely]: it'll very probably rain (about +10).

`la'aru'e ba snime` [snow-likely]: snow is likely (about +3).

`la'acu'i la .kim. ba jinga` [kim-wins-even]: Kim winning is even odds.

`la'anaisai lo nu la .bob. klama cu ba lerci` [bob-late-very-unlikely]: Bob's coming is very unlikely to be late (about −10).

### Drills

1. What does `la'asai` aim at, in decibans?
2. About what odds is +3 dB?
3. About what percent is −10 dB?
4. You'd put something at +4 dB. Which rough word covers it?
5. You'd give 10 to 1 against. Which rough word fits?

### Answers

1. +10 dB, that is 10 to 1 or 91%.
2. 2 to 1 (67%), since +3 doubles the odds.
3. About 9%: odds of 1 to 10 make 1 chance in 11.
4. `la'aru'e`, which covers +1.5 to +6.5.
5. `la'anaisai` (about −10).

## Lesson 2: Saying the exact number

When you want the number itself, put it in front of `la'a'o`. It works like an attitudinal: at the start of a sentence it gives your belief in the whole claim.

`ci la'a'o ba carvi .i ja'o mi ba bevri lo santa` [rain-plus-three]: I'd give rain +3 (2 to 1), so I'll take an umbrella.

`ni'u ze la'a'o mi ba jinga` [win-minus-seven]: I'd put my winning at −7 (1 to 5).

The number takes Lojban's comparison prefixes: `su'o` at least, `su'e` at most, `za'u` more than, `me'i` less than, `ji'i` about. Stack two for a range, and use `xo` to ask.

`su'o pano la'a'o ba glare` [hot-at-least]: at least +10 that it'll be hot.

`ji'i reno la'a'o la .bob. ba klama` [bob-comes-about-twenty]: roughly +20 that Bob will come.

`su'o ci la'a'o su'e pano la'a'o la .bob. ba klama` [bob-comes-range]: between +3 and +10.

`xo la'a'o la .bob. ba klama` [ask-bob-comes-indicator]: how many decibans do you give Bob coming?

To talk about a belief instead of just having one, use the predicate `cu'o'o`: x1 (an event) has log-odds n dB, under condition x2, for holder x3. With x3 empty it means the speaker, or the listener in a question.

`lo nu ba carvi cu mu cu'o'o` [rain-claim-five]: rain is +5 (3 to 1).

`lo nu ba carvi cu mu cu'o'o lo nu lo tsani cu grusi` [rain-given-grey]: if the sky is grey, rain is +5.

`lo nu ba snime cu pano cu'o'o fi la .bob.` [bob-gives-snow]: Bob gives snow +10.

Percent stays sayable with plain Lojban `cu'o`: `lo nu do ba klama cu pibi cu'o` [you-come-eighty] is an 80% chance you'll come.

### Drills

1. What odds does `ni'u ze la'a'o` give?
2. Which fragment says "at most +10": `su'o pano la'a'o` or `su'e pano la'a'o`?
3. In `lo nu ba snime cu pano cu'o'o fi la .bob.` [bob-gives-snow], whose belief is +10?
4. How do you ask someone for their number, as an indicator?

### Answers

1. 1 to 5: −7 is −10 + 3, a tenth of the odds, then doubled.
2. `su'e pano la'a'o`. `su'o` is at least.
3. Bob's: `fi` fills x3, the holder.
4. `xo la'a'o` at the start of the sentence.

## Lesson 3: Adding evidence

A clue has a weight in decibans: how many times likelier you are to see it if the claim is true than if it's false, on the same scale. A clue four times likelier when someone is sick is worth +6; a clue ten times likelier when they're well is worth −10. Say the weight with `ja'o'o`: x1 (the clue) is n dB of evidence for x2 (the claim).

`lo nu lo tsani cu grusi cu ci ja'o'o lo nu ba carvi` [grey-sky-evidence]: a grey sky is +3 evidence for rain.

`lo nu la .bob. cu pu tavla mi cu ni'u pano ja'o'o lo nu la .bob. cu sipna` [talked-not-asleep]: Bob having just talked to me is −10 evidence that he's asleep.

To update, add the weight to where you started. That is Bayes' rule, exactly, in deciban form. Mark the result with `ja'o`, "I conclude".

`no la'a'o ba carvi .i lo nu lo tsani cu grusi cu ci ja'o'o lo nu ba carvi .i ja'o ci la'a'o ba carvi` [grey-update]: 0, plus 3, makes +3.

`ni'u pano la'a'o la .bob. cu bilma .i lo nu la .bob. cu glare cu xa ja'o'o lo nu la .bob. cu bilma .i ja'o ni'u vo la'a'o la .bob. cu bilma` [fever-update]: −10, plus 6, makes −4.

The result can be rough: `ci la'a'o ba carvi .i lo nu lo tsani cu manku cu ze ja'o'o lo nu ba carvi .i ja'o la'asai ba carvi` [rough-result-update] goes from +3 to +10 and says "very likely".

### Drills

1. Rain starts at 0 dB. A grey sky is worth +3. Where is rain now?
2. Bob being sick starts at −10. His fever is worth +6. Where is it now?
3. You gave Bob coming +7. He's sick, which counts −10. Where is it now?
4. Rain starts at +3; a dark sky adds +7. Which rough word fits the result?

### Answers

1. +3 dB (2 to 1).
2. −4 dB (about 28%).
3. −3 dB (1 to 2).
4. `la'asai`: +10 is its anchor.

## Lesson 4: The overlap habit

Adding works for one clue. Two clues add in full only if, once you know whether the claim is true, one tells you nothing more about the other. A cough and a fever often travel together for a reason of their own, the same infection, so once you've counted the cough the fever tells you less. Counting both in full counts that shared part twice. Before every sum, ask: do these overlap?

Say the overlap with `ku'a'o`: x1 and x2 (two clues) overlap by n dB as evidence for x3. Subtract it from their sum. Zero means they add in full. Close x2 with `kei` so the claim lands in x3.

`lo nu la .bob. cu kafke cu re ku'a'o lo nu la .bob. cu glare kei lo nu la .bob. cu bilma` [cough-fever-overlap]: the cough and the fever overlap by 2.

`lo nu la .bob. cu glare cu no ku'a'o lo nu la .bob. cu tatpi kei lo nu la .bob. cu bilma` [fever-tired-independent]: the fever and the tiredness add in full.

A full update with two clues:

`ni'u xa la'a'o la .bob. cu bilma .i lo nu la .bob. cu kafke cu ze ja'o'o lo nu la .bob. cu bilma .i lo nu la .bob. cu glare cu xa ja'o'o lo nu la .bob. cu bilma .i lo nu la .bob. cu kafke cu re ku'a'o lo nu la .bob. cu glare kei lo nu la .bob. cu bilma .i ja'o mu la'a'o la .bob. cu bilma` [two-clues-overlap-update]: −6, plus 7, plus 6, minus 2, makes +5.

Where does an overlap number come from? Weigh one clue a second time, given the other, with x4 of `ja'o'o` (introduced by `fo`). The drop is the overlap:

`lo nu la .bob. cu kafke cu ze ja'o'o lo nu la .bob. cu bilma .i lo nu la .bob. cu kafke cu mu ja'o'o lo nu la .bob. cu bilma kei fo lo nu la .bob. cu glare .i ja'o lo nu la .bob. cu kafke cu re ku'a'o lo nu la .bob. cu glare kei lo nu la .bob. cu bilma` [overlap-from-background]: 7 alone, 5 given the fever, so they overlap by 2.

That also gives a second way to update: weigh each new clue given the ones already counted, and just add. `ni'u pano la'a'o la .bob. cu bilma .i lo nu la .bob. cu kafke cu ze ja'o'o lo nu la .bob. cu bilma .i lo nu la .bob. cu glare cu vo ja'o'o lo nu la .bob. cu bilma kei fo lo nu la .bob. cu kafke .i ja'o pa la'a'o la .bob. cu bilma` [background-update] goes −10, +7, +4 to +1.

For a third clue, its overlap is with the clues already counted, joined into one event with `gi'e`:

`ni'u pano la'a'o la .bob. cu bilma .i lo nu la .bob. cu kafke cu ze ja'o'o lo nu la .bob. cu bilma .i lo nu la .bob. cu tatpi cu vo ja'o'o lo nu la .bob. cu bilma .i lo nu la .bob. cu kafke cu ci ku'a'o lo nu la .bob. cu tatpi kei lo nu la .bob. cu bilma .i lo nu la .bob. cu glare cu xa ja'o'o lo nu la .bob. cu bilma .i lo nu la .bob. cu glare cu re ku'a'o lo nu la .bob. cu kafke gi'e tatpi kei lo nu la .bob. cu bilma .i ja'o re la'a'o la .bob. cu bilma` [three-clue-chain-update]: −10 +7 +4 −3 +6 −2 = +2.

### Drills

1. Start at −6. Clues worth +7 and +6 overlap by 2. Where do you end?
2. A cough alone is worth +7. Given a fever it's worth +5. How much do they overlap?
3. Start at −10. Cough +7, tiredness +4 (overlap 3), then fever +6, which overlaps the first two by 2. Where do you end?
4. A grey sky and a dark sky, as clues for rain: should you ask about overlap, and why?

### Answers

1. +5 dB (3 to 1).
2. 2 dB.
3. +2 dB (61%).
4. Yes: both come from the same thick cloud, so seeing one makes the other likelier whether or not it rains, and the second adds less than its full weight.

## Lesson 5: Counts as natural frequencies

Lojban's quantifiers already say counts, and Lojprob keeps them for counting: `re lo mu gerku cu xagji` [two-of-five-dogs] is two of the five dogs being hungry, and `so'e lo mlatu cu sipna` [most-cats-sleep] is most of the cats sleeping. A count is not a belief. It becomes one when you conclude it, with `ja'o`:

`re lo pano gerku cu bilma .i la .reks. cu gerku .i ja'o ni'u xa la'a'o la .reks. cu bilma` [count-to-belief-dog]: two of ten dogs are sick, so Rex is 2 to 8, which is −6.

Counts are also the easiest way to get a hard update right. People asked a medical-test question in percentages mostly get it wrong, and many more get it right when the same facts are told as counts. So when an update feels slippery, picture a crowd and count. Here is one problem told both ways.

As counts: `pano lo panono prenu cu bilma` [ten-of-hundred-sick], `bi lo pano bilma cu kafke` [eight-of-ten-sick-cough], `pabi lo sono kanro cu kafke` [eighteen-of-ninety-well-cough]. Bob coughs. Among the coughers, 8 are sick and 18 are healthy, so Bob is 8 to 18:

`pano lo panono prenu cu bilma .i bi lo pano bilma cu kafke .i pabi lo sono kanro cu kafke .i la .bob. cu prenu gi'e kafke .i ja'o ni'u ci pi mu la'a'o la .bob. cu bilma` [cough-counts-update]

As decibans: 10 to 90 is −9.5. A cough is 80% likely if sick and 20% if not, four times likelier, so it's worth +6. And −9.5 + 6 = −3.5:

`ni'u so pi mu la'a'o la .bob. cu bilma .i lo nu la .bob. cu kafke cu xa ja'o'o lo nu la .bob. cu bilma .i ja'o ni'u ci pi mu la'a'o la .bob. cu bilma` [cough-decibans-update]

Both give −3.5 dB, about 31%. Use whichever you can see.

### Drills

1. Ten of a hundred people are sick. What is one person's chance of being sick, in decibans?
2. Among the coughers there are 8 sick and 18 healthy. In decibans?
3. Two of ten dogs are sick. In decibans?
4. Three of ten people are sick. In decibans, to one decimal?

### Answers

1. −9.5 dB: odds of 10 to 90.
2. −3.5 dB: odds of 8 to 18, about 31%.
3. −6 dB: odds of 2 to 8, which is 1 to 4.
4. −3.7 dB: odds of 3 to 7.

## Lesson 6: Traps

These all parse, which is what makes them traps: the grammar accepts them and means something else.

`la .bob. ba klama ci la'a'o` [trap-end-indicator]: at the end, `la'a'o` covers only `klama`, the word before it. Put it at the front for the whole claim.

`ci la'a la .bob. ba klama` [trap-dropped-o-bob]: without its `'o`, `ci la'a` is a count, "three of the Bobs", with `la'a` on the number.

`lo nu ba carvi cu pibi cu'o'o` [trap-cuho-for-cuhoho]: 0.8 dB, about 55%, not 80%. Percent goes with `cu'o`; 80% is about +6 with `cu'o'o`.

`lo nu la .bob. cu kafke cu re ku'a'o lo nu la .bob. cu glare lo nu la .bob. cu bilma` [trap-overlap-no-kei]: with no `kei`, the claim becomes the fever's second place, "hot by the standard of being sick", and x3 is left empty.

`pabi lo sozo kanro cu kafke` [trap-zo-for-zero]: zero is `no`; `zo` quotes the next word, so this is "eighteen of the nine 'kanro'". Ninety is `sono`.

`la'aru'e pano la'a'o ba carvi` [trap-rough-mismatch]: "likely" covers +1.5 to +6.5, so it can't go with +10. Pick one, or make them agree.

### Drills

1. What's wrong with ending a sentence with `ci la'a'o`?
2. Someone writes ninety as `sozo`. What does the parser hear?
3. You want to say "80% chance of rain" with `cu'o'o`. What number do you use?
4. Your `ku'a'o` claim's hypothesis ended up inside the second clue. What did you forget?

### Answers

1. It attaches to the last word only, not the claim.
2. `so` (nine) followed by `zo`, which quotes the next word.
3. About `xa` (+6): 80% is odds of 4 to 1, which is +6 dB.
4. `kei` after the second clue.
