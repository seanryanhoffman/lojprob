"""tools/lint.py, the trap checker: silent on every good sentence in the sentence sources, and
flags every trap and bad sentence, each trap with the rule that explains it."""
import json
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import lint as L  # noqa: E402


def sources():
    lex = json.load(open(os.path.join(ROOT, 'lexicon', 'lexicon.json'), encoding='utf8'))
    out = []
    for src in lex['sentence_sources']:
        d = json.load(open(os.path.join(ROOT, src), encoding='utf8'))
        out += d if isinstance(d, list) else d['sentences']
    return out


SENTENCES = sources()
RESULTS = dict(zip([s['id'] for s in SENTENCES], L.lint([s['text'] for s in SENTENCES])))

# The rule each trap must trigger.
TRAP_RULES = {
    'trap-jahoho-rival-no-kei': 'missing-kei', 'trap-jahoho-background-no-kei': 'missing-kei',
    'trap-cuhoho-holder-no-kei': 'missing-kei', 'trap-overlap-no-kei': 'missing-kei',
    'trap-lahaho-at-end': 'end-indicator', 'trap-end-indicator': 'end-indicator',
    'trap-dropped-o-lahao': 'dropped-o', 'trap-dropped-o-cuhoo': 'dropped-o', 'trap-dropped-o-bob': 'dropped-o',
    'trap-kuhaho-chain-e': 'overlap-with-e', 'trap-chain-with-e': 'overlap-with-e',
    'trap-lahaho-two-numbers': 'slip', 'trap-two-numbers-bob': 'slip',
    'trap-laha-mismatch': 'slip', 'trap-rough-mismatch': 'slip',
    'trap-sei-no-sehu': 'sei-no-sehu', 'trap-cuho-for-cuhoho': 'fraction-decibans',
    'trap-zo-for-zero': 'zo-in-number',
}


class Lint(unittest.TestCase):
    def test_good_sentences_are_silent(self):
        for s in SENTENCES:
            if s['kind'] == 'good':
                with self.subTest(s['id']):
                    self.assertEqual(RESULTS[s['id']], [])

    def test_every_trap_has_its_rule(self):
        traps = [s['id'] for s in SENTENCES if s['kind'] == 'trap']
        self.assertEqual(sorted(traps), sorted(TRAP_RULES), 'a trap was added or removed: update TRAP_RULES')
        for t in traps:
            with self.subTest(t):
                self.assertIn(TRAP_RULES[t], [r for r, _ in RESULTS[t]])

    def test_bad_sentences_do_not_parse(self):
        for s in SENTENCES:
            if s['kind'] == 'bad':
                with self.subTest(s['id']):
                    self.assertEqual(RESULTS[s['id']][0][0], 'no-parse')

    def test_hints(self):
        rules = lambda t: [r for r, _ in L.lint([t])[0]]
        self.assertIn('spelling', rules("ci la'a'u ba carvi"))
        self.assertIn('placeholder', rules("ci lei'a ba carvi"))
        self.assertIn('wrong-role', rules("ci cu'o'o ba carvi"))
        self.assertIn('zo-in-number', rules("re lo sozo gerku cu xagji"))
        self.assertEqual(rules("ci la'a'o la .bob. ba klama"), [])

    def test_numbers(self):
        self.assertEqual(L.pa_parts('pano'), ['pa', 'no'])
        self.assertEqual(L.pa_parts("ni'uze"), ["ni'u", 'ze'])
        self.assertIsNone(L.pa_parts('sozo'))
        self.assertIsNone(L.pa_parts('klama'))


if __name__ == '__main__':
    unittest.main()
