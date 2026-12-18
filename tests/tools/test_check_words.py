"""Offline tests for tools/check_words.py: the approved words pass, and the clash rules catch the
problems found in M1 (each old placeholder clashed with an existing word). No network needed."""
import importlib.util, os, sys, unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
spec = importlib.util.spec_from_file_location('check_words', os.path.join(ROOT, 'tools', 'check_words.py'))
cw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cw)
SNAP = cw.load_snapshot()
APPROVED = cw.load_new_words()
OTHERS = [w['form'] for w in APPROVED]


def clashes(word, slot):
    return cw.check(word, slot, SNAP, OTHERS)[0]


class Snapshot(unittest.TestCase):
    def test_snapshot_looks_complete(self):
        words = {e['w'] for e in SNAP['entries']}
        self.assertGreater(len(words), 1700)
        for w in ("cu'o", "la'a", "cu'oi'e", "mu'ei", "lai'a"):
            self.assertIn(w, words)
        self.assertRegex(SNAP['fetched'], r'^\d{4}-\d\d-\d\d$')


class ApprovedWords(unittest.TestCase):
    def test_four_words(self):
        self.assertEqual(OTHERS, ["la'a'o", "cu'o'o", "ja'o'o", "ku'a'o"])

    def test_approved_words_have_no_clash(self):
        for w in APPROVED:
            self.assertEqual(clashes(w['form'], w['selmaho']), [], w['form'])

    def test_cli_exits_zero_offline(self):
        self.assertEqual(cw.main([]), 0)


class ClashRules(unittest.TestCase):
    def assertClash(self, word, slot, fragment):
        found = clashes(word, slot)
        self.assertTrue(any(fragment in c for c in found), f'{word}: {found}')

    def test_old_placeholders_clash(self):
        self.assertClash("lei'a", 'MAI', "lai'a")    # same class, old probability suffix
        self.assertClash("cu'o'e", 'MOI', "cu'oi'e")  # same class, odds
        self.assertClash("jei'e", 'MOI', "jei'o")    # same class
        self.assertClash("nu'ei", 'MOI', "mu'ei")    # probability word

    def test_taken(self):
        self.assertClash("cu'o", 'MOI', 'taken')

    def test_apostrophe_only(self):
        self.assertClash("cu'o'i", 'MOI', "cu'oi")

    def test_one_letter_from_another_lojprob_word(self):
        self.assertClash("za'a'o", 'MOI', "la'a'o")

    def test_shape(self):
        self.assertClash('blabi', 'MOI', 'not shaped')
        self.assertTrue(cw.is_experimental_shape("ku'a'o"))
        self.assertTrue(cw.is_experimental_shape("bai'ai"))
        self.assertFalse(cw.is_experimental_shape("cu'o"))

    def test_similar_consonant_is_a_warning(self):
        _, warnings, _ = cw.check("cu'o'o", 'MOI', SNAP, OTHERS)
        self.assertTrue(any("su'o'o" in w for w in warnings), warnings)

    def test_one_letter(self):
        self.assertEqual(cw.one_letter("cu'o'e", "cu'oi'e")[0], 'add/drop')
        self.assertEqual(cw.one_letter("lei'a", "lai'a"), ('change', 'e', 'a'))
        self.assertIsNone(cw.one_letter("la'a'o", "cu'o'o"))


if __name__ == '__main__':
    sys.exit(0 if unittest.main(exit=False, verbosity=1).result.wasSuccessful() else 1)
