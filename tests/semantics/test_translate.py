"""Tests for the translator (semantics/translate.py) and the model checker (semantics/model.py), M4.

- RULES.md: every example written "`text` [id] gives LINE" must be what the translator gives.
- Chosen grammar cases translate to the expected lines; slips are reported, not translated.
- Every good grammar case either translates or is reported as outside the core (no crash).
- corpus/corpus.json (M5): each sentence with "translator": true translates to exactly its
  "formal" lines; with false, the translator must report it as outside the core.
- Model checks: the Alice update chain is true on a model built from its numbers (posterior
  exactly -10 + 7 + 4 - 3 = -2 dB) and false when a number is wrong; quantifiers, bands,
  belief time, holders and questions.
Standard library only; needs node and build/lojprob.js.
"""
import json, math, os, re, sys, unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'semantics'))
import translate as T  # noqa: E402
import model as M  # noqa: E402


def load(p):
    with open(os.path.join(ROOT, p), encoding='utf8') as f:
        return json.load(f)


CASES = {c['id']: c for c in load('tests/grammar/cases.json')}
CORPUS = load('corpus/corpus.json')['sentences'] if os.path.exists(os.path.join(ROOT, 'corpus/corpus.json')) else []
ALL_TEXTS = sorted({c['text'] for c in CASES.values()} | {s['text'] for s in CORPUS})
TREES = dict(zip(ALL_TEXTS, T.parse_trees(ALL_TEXTS)))


def lines(text):
    tree = TREES[text] if text in TREES else T.parse_trees([text])[0]
    return T.translate_tree(tree)


def case(cid):
    return lines(CASES[cid]['text'])


EXPECTED = {
    'lahaho-sentence': ['ATT dB[speaker](FUT carvi) = 3'],
    'lahaho-negative': ['ATT dB[speaker](¬klama(listener)) = -3'],
    'lahaho-decimal': ['ATT dB[speaker](FUT carvi) = 3.5'],
    'lahaho-approx': ['ATT dB[speaker](FUT carvi) ≈ 10'],
    'lahaho-question': ['ASK dB[listener](FUT carvi) = ?'],
    'lahaho-after-sumti': ['ATT dB[speaker](klama(speaker, lo zarci)) = 3 {focus: speaker}'],
    'lahaho-after-selbri': ['ATT dB[speaker](klama(speaker, lo zarci)) = 3 {focus: klama}'],
    'lahaho-with-laha': ['ATT dB[speaker](FUT carvi) = 10'],
    'lahaho-range': ['ATT dB[speaker](FUT carvi) ≥ 3', 'ATT dB[speaker](FUT carvi) ≤ 10'],
    'lahaho-first-sentence': ['ATT dB[speaker](bilma(alis)) = 3', 'ASSERT bilma(bob)'],
    'lahaho-with-evidential': ['ATT dB[speaker](kafke(alis)) = 3', 'EVID observe: kafke(alis)'],
    'laha-rain': ['ATT dB[speaker](FUT carvi) > 0'],
    'laha-nai-cai-rain': ['ATT dB[speaker](FUT carvi) < -15.5'],
    'laha-cuhi-coin': ['ATT dB[speaker](sedja\'o(lo sicni)) ∈ (-1.5, 1.5)'],
    'cuhoho-holder': ['ASSERT dB[listener](FUT carvi) = 3'],
    'cuhoho-question': ['ASK dB[listener](FUT carvi) = ?'],
    'cuhoho-yes-no': ['ASK dB[listener](FUT carvi) = 3'],
    'cuhoho-tense': ['ASSERT dB[speaker@past](FUT carvi) = 3'],
    'cuhoho-inner-tense': ['ASSERT dB[speaker](PAST klama(listener)) = 3'],
    'cuhoho-inner-negation': ['ASSERT dB[speaker](¬klama(listener)) = 3'],
    'cuhoho-range': ['ASSERT (dB[speaker](FUT carvi) ≥ 3) ∧ (dB[speaker](FUT carvi) ≤ 10)'],
    'cuhoho-connected': ['ASSERT dB[speaker](carvi) = 3', 'ASSERT dB[speaker](snime) = -10'],
    'cuhoho-nested': ['ASSERT jinvi(speaker, [dB[speaker](FUT carvi) = 3])'],
    'cuhoho-duhu': ['ASSERT dB[speaker](bilma(alis)) = 3'],
    'cuho-percent': ['ASSERT P[speaker](FUT carvi) = 0.5'],
    'jahoho-rival': ['ASSERT W[speaker](kafke(alis) ⇒ bilma(alis) vs ¬bilma(alis)) = 7'],
    'jahoho-question': ['ASK W[listener](kafke(alis) ⇒ bilma(alis)) = ?'],
    'kuhaho-rival': ['ASSERT OV[speaker](kafke(alis), tatpi(alis) ⇒ bilma(alis) vs ¬bilma(alis)) = 3'],
    'kuhaho-negative': ['ASSERT OV[speaker](kafke(alis), tatpi(alis) ⇒ bilma(alis)) = -2'],
    'update-chain-three': [
        'ATT dB[speaker](bilma(alis)) = -2',
        'ASSERT W[speaker](glare(alis) ⇒ bilma(alis)) = 6',
        'ASSERT OV[speaker](glare(alis), kafke(alis) ∧ tatpi(alis) ⇒ bilma(alis)) = 2',
        'ATT dB[speaker](bilma(alis)) = 2',
        'EVID conclude: bilma(alis)'],
    'quant-most': ['ASSERT MOST x ∈ lo cipni: vofli(x)'],
}

SLIPS = ['trap-lahaho-two-numbers', 'trap-dropped-o-cuhoo', 'trap-laha-mismatch']


class Rules(unittest.TestCase):
    def test_rules_examples(self):
        with open(os.path.join(ROOT, 'semantics', 'RULES.md'), encoding='utf8') as f:
            text = f.read()
        found = re.findall(r'`([^`]+)` \[([a-z0-9-]+)\] gives ([A-Z]+ .+?)(?:, linear form (.+))?\.\n', text)
        self.assertGreaterEqual(len(found), 6)
        for sentence, sid, line, lin in found:
            with self.subTest(sid):
                self.assertEqual(lines(sentence), [line])
                if lin:
                    self.assertEqual(T.linear_of(T.formulas(T.parse_trees([sentence])[0])[0]), lin)


class Translation(unittest.TestCase):
    def test_expected(self):
        for cid, want in EXPECTED.items():
            with self.subTest(cid):
                self.assertEqual(case(cid), want)

    def test_text_initial_evidential(self):
        # At the very start of a text an evidential covers every sentence; after a leading .i
        # it covers the first sentence only (RULES.md rule 8).
        spread = lines("za'a lo tsani cu grusi .i ja'o la'aru'e ba carvi")
        kept = lines(".i za'a lo tsani cu grusi .i ja'o la'aru'e ba carvi")
        self.assertIn('EVID observe: FUT carvi', spread)
        self.assertNotIn('EVID observe: FUT carvi', kept)
        self.assertIn('EVID observe: grusi(lo tsani)', kept)
        self.assertIn('EVID conclude: FUT carvi', kept)

    def test_slips(self):
        for cid in SLIPS:
            with self.subTest(cid):
                self.assertRaises(T.Slip, case, cid)
        self.assertRaises(T.Slip, lines, "la'anaisai ci la'a'o ba carvi")

    def test_every_good_case_translates_or_is_outside_core(self):
        ok = 0
        for c in CASES.values():
            if c['kind'] != 'good':
                continue
            try:
                lines(c['text'])
                ok += 1
            except T.Unsupported:
                pass
        self.assertGreaterEqual(ok, 55)  # all good cases but cuhoho-description and sei-cuhoho (outside the core)

    def test_linear(self):
        f = T.formulas(T.parse_trees(["lo nu ba carvi cu su'omu cu'o'o"])[0])[0]
        self.assertEqual(T.linear_of(f), 'P[speaker](FUT carvi) − 3.162·P[speaker](¬FUT carvi) ≥ 0')

    def test_corpus(self):
        for s in CORPUS:
            if s.get('kind', 'good') != 'good':
                continue
            with self.subTest(s['id']):
                if s['translator']:
                    self.assertEqual(lines(s['text']), s['formal'])
                else:
                    self.assertRaises(T.Unsupported, lines, s['text'])


def alice_model(overlap_ok=True):
    """Sick at -10 dB; cough +7, tired +4, overlapping by 3 (so together +8)."""
    prior = 10 ** -1 / (1 + 10 ** -1)

    def joint(pc, pt, pct):
        return {(1, 1): pct, (1, 0): pc - pct, (0, 1): pt - pct, (0, 0): 1 - pc - pt + pct}
    healthy = joint(.1, .2, .05)
    sick = joint(.1 * 10 ** .7, .2 * 10 ** .4, .05 * 10 ** (.8 if overlap_ok else 1.1))
    worlds, meas = {}, {}
    for s in (0, 1):
        for (c, t), p in (sick if s else healthy).items():
            name = f'w{s}{c}{t}'
            worlds[name] = {'facts': [f for f, b in (('bilma(alis)', s), ('kafke(alis)', c), ('tatpi(alis)', t)) if b]}
            meas[name] = (prior if s else 1 - prior) * p
    return {'actual': 'w111', 'worlds': worlds, 'measures': {'speaker': meas}}


CHAIN = CASES['update-chain']['text']


class Model(unittest.TestCase):
    def test_update_chain_true(self):
        results = M.check_text(alice_model(), CHAIN.split(' .i ja\'o ')[0])
        self.assertTrue(all(ok for _, ok in results), results)

    def test_posterior_is_the_sum(self):
        m = alice_model()
        a = T.Term('alis')
        p = M.prob(m, 'speaker', T.Atom('bilma', [a]), T.And([T.Atom('kafke', [a]), T.Atom('tatpi', [a])]))
        self.assertAlmostEqual(M.db(p), -10 + 7 + 4 - 3, places=9)

    def test_wrong_overlap_is_false(self):
        results = dict(M.check_text(alice_model(overlap_ok=False), CHAIN.split(' .i ja\'o ')[0]))
        self.assertFalse(results['ASSERT OV[speaker](kafke(alis), tatpi(alis) ⇒ bilma(alis)) = 3'])
        self.assertTrue(results['ASSERT W[speaker](kafke(alis) ⇒ bilma(alis)) = 7'])

    def test_quantifiers(self):
        m = {'actual': 'w', 'worlds': {'w': {'ext': {'cipni': ['a', 'b', 'c'], 'vofli': ['a', 'b'],
                                                     'prenu': list('abcdefghij'), 'bilma': ['a', 'b', 'c']}}},
             'measures': {}}
        self.assertEqual(M.check_text(m, "so'e lo cipni cu vofli"), [('ASSERT MOST x ∈ lo cipni: vofli(x)', True)])
        self.assertEqual(M.check_text(m, 'ci lo pano prenu cu bilma')[0][1], True)
        m['worlds']['w']['ext']['vofli'] = ['a']
        self.assertEqual(M.check_text(m, "so'e lo cipni cu vofli")[0][1], False)
        self.assertIsNone(M.check_text(m, "so'a lo cipni cu vofli")[0][1])  # vague

    def test_bands_holders_time_questions(self):
        rain = {'w1': {'facts': ['FUT carvi']}, 'w2': {'facts': []}}
        m = {'actual': 'w1', 'worlds': rain,
             'measures': {'speaker': {'w1': 10, 'w2': 1}, 'listener': {'w1': 1, 'w2': 1},
                          'speaker@past': {'w1': 2, 'w2': 1}}}
        self.assertEqual(M.check_text(m, "la'asai ba carvi")[0][1], True)        # +10 dB is in (6.5, 15.5)
        self.assertEqual(M.check_text(m, "la'aru'e ba carvi")[0][1], False)
        self.assertEqual(M.check_text(m, "lo nu ba carvi cu pano cu'o'o")[0][1], True)
        self.assertEqual(M.check_text(m, "lo nu ba carvi cu no cu'o'o fi do")[0][1], True)
        self.assertEqual(M.check_text(m, "lo nu ba carvi cu pu ci cu'o'o")[0][1], True)  # 2 : 1 earlier
        self.assertIsNone(M.check_text(m, "lo nu ba carvi cu xo cu'o'o")[0][1])
        self.assertEqual(M.check_text(m, "lo nu ba carvi cu ji'i bi cu'o'o")[0][1], False)  # 10 is not within 8 ± 1.6
        self.assertEqual(M.check_text(m, "lo nu ba carvi cu ji'i so cu'o'o")[0][1], True)   # 10 is within 9 ± 1.8
        self.assertTrue(math.isinf(M.db(1.0)))


if __name__ == '__main__':
    sys.exit(0 if unittest.main(exit=False, verbosity=1).result.wasSuccessful() else 1)
