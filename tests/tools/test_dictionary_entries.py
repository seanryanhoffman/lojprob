"""tools/dictionary_entries.py builds paste-ready dictionary entries from the lexicon."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
import dictionary_entries as de  # noqa: E402


class DictionaryEntries(unittest.TestCase):
    def test_one_entry_per_word(self):
        es = de.entries()
        self.assertEqual([e['word'] for e in es], ["la'a'o", "cu'o'o", "ja'o'o", "ku'a'o"])
        for e in es:
            self.assertEqual(e['type'], 'experimental cmavo')
            self.assertTrue(e['glosswords'])
            self.assertNotIn('approved M', e['definition'] + e['notes'])

    def test_notation(self):
        self.assertEqual(de.tex('x1 is n decibans for x2, nothing else'),
                         '$x_{1}$ is $n$ decibans for $x_{2}$, nothing else')
        moi = [e for e in de.entries() if e['selmaho'] == 'MOI']
        for e in moi:
            self.assertIn('$x_{1}$', e['definition'])
            self.assertIn('$n$', e['definition'])


if __name__ == '__main__':
    unittest.main()
