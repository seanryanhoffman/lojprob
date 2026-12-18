# Design brief: Lojprob, a probabilistic branch of Lojban

## What I want and why

I want a branch of Lojban called Lojprob that builds probabilistic logic into the language itself, so that degrees of belief, likelihood, evidence and updating can be expressed precisely and quickly enough to speak aloud and to think in. Lojban already makes predicate logic speakable. Lojprob should do the same for reasoning under uncertainty. I'm learning Lojban now, and I want to learn Lojprob after it, so it has to be learnable by a person, not only well-defined on paper.

I'm not a linguist or a logician yet. Explain your choices in plain language, and treat this as my vision, not a spec: improve it wherever you know better.

## Step 1: research, then ask, then propose

Research first, and back your conclusions with sources.

1. How Lojban already handles uncertainty and evidence. Leads to verify against the real sources: attitudinals for likelihood and certainty, evidentials, the probability word cu'o, the word lakne, and how quantifiers work. Build on what exists before inventing anything.
2. The main kinds of probabilistic logic and probabilistic semantics: credence versus frequency, conditional probability, independence, Bayesian updating, probabilistic quantifiers ("most", "almost all"), and how formal semantics handles uncertainty. Pick the foundation that's both rigorous and usable in live speech, and say why.
3. What people can actually compute and hold in their heads while speaking. For example, whether coarse scales or log-odds expressed as small whole numbers make updating mentally easy. Recommend a design that's precise when needed and fast by default.
4. Lessons from other engineered languages and their extensions, about what makes additions learnable or not.

The real materials: the Lojban grammar and parser at https://github.com/lojban/ilmentufa (camxes.peg and camxes.js), The Complete Lojban Language v1.1 at https://lojban.org/cll, and the dictionary at https://lensisku.lojban.org. Read them, don't work from memory: model-written Lojban is often wrong, and every Lojban or Lojprob example you write has to pass the parser.

Then ask me all your questions in one batch. Then write a short proposal: the approach, what it adds or changes compared with Lojban, a few example sentences with glosses, and the main risks and open questions. Wait for my OK before writing the full spec.

## Decisions that need me

These shape the language, and the language is mine:

- Whether Lojprob is a strict superset of Lojban (every valid Lojban sentence stays valid and keeps its meaning) or is allowed to break compatibility. My starting preference is superset; tell me if that costs too much.
- The probability foundation and the default way of saying numbers and degrees.
- Any new words or grammar rules, before they're final.

Decide yourself and tell me afterwards: file layout, tooling, test structure, and the wording of the documentation.

## What done looks like for v1

1. A spec (SPEC.md) in plain language, covering every addition, what it means formally, and how it interacts with existing Lojban grammar.
2. A grammar file extending camxes.peg, with a parser built from it. The existing Lojban test corpus still passes (if it's a superset), and a new Lojprob test corpus of grammatical and ungrammatical sentences passes too.
3. A lexicon file of every new or changed word, in a machine-readable format (JSON or similar), with definitions and place structures.
4. Formal semantics: a defined translation from Lojprob sentences into a probabilistic logic, with a working translator for a core subset, tested on the example corpus.
5. An example corpus of at least 100 sentences covering everyday speech, reasoning out loud and updating beliefs, each with a gloss, an English translation and its formal meaning. Every sentence parses.
6. A short learner's introduction written for someone who knows basic Lojban.
7. A list of open questions, weak spots and suggested next steps.
8. A check script that runs all the tests above and passes.

The lexicon, grammar, corpus and learner's introduction should be easy for a separate learning app to import later as a course.

## How to work

- Break the work into milestones and keep PLAN.md and PROGRESS.md current, so each milestone can run in a fresh session and a separate fresh session can review it.
- Back up claims with sources, and name your assumptions and weak spots.
- If the same mistake happens twice, fix it in the system (a test, a check, or a rule) rather than one instance at a time.