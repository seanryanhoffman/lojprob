#!/usr/bin/env python3
"""Print the four Lojprob words as entries ready to paste into the Lojban dictionary
(lensisku / jbovlaste), built from lexicon/lexicon.json so they match the approved definitions.

  python3 tools/dictionary_entries.py          readable text, one block per word
  python3 tools/dictionary_entries.py --json   the same as JSON

Dictionary style: places as $x_{1}$, the number as $n$, type "experimental cmavo".
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LEXICON = os.path.join(HERE, '..', 'lexicon', 'lexicon.json')

GLOSS = {
    'lahaho': ['decibans of belief', 'I give it n decibans'],
    'cuhoho': ['log-odds', 'decibans of probability'],
    'jahoho': ['evidence weight', 'decibans of evidence'],
    'kuhaho': ['evidence overlap', 'redundant evidence'],
}


def tex(text):
    """Plain definition text -> dictionary notation."""
    text = re.sub(r'\bx(\d)\b', r'$x_{\1}$', text)
    return re.sub(r'(?<![\w$])n(?![\w}])', '$n$', text)


def entries():
    lex = json.load(open(LEXICON, encoding='utf-8'))
    out = []
    for e in lex['entries']:
        if e['kind'] != 'word':
            continue
        places = '; '.join(
            f"{p['place']} {p['role']}" + (f" (default: {p['if_empty']})" if p.get('if_empty') else '')
            for p in e['places'])
        notes = (f"Lojprob, a probabilistic extension of Lojban: {e['form']} is {e['base']['form']} "
                 f"({e['base']['meaning']}) plus 'o. Decibans: 0 is even odds, +10 is 10 to 1, -10 is 1 to 10.")
        if places:
            notes += ' Places: ' + places + '.'
        notes = tex(notes)
        out.append({
            'word': e['form'],
            'type': 'experimental cmavo',
            'selmaho': e['selmaho'],
            'definition': tex(re.sub(r' \(approved M\d\)', '', e['definition'])),
            'notes': re.sub(r' \(approved M\d\)', '', notes),
            'glosswords': GLOSS.get(e['id'], []),
        })
    return out


def main():
    es = entries()
    if '--json' in sys.argv:
        print(json.dumps(es, ensure_ascii=False, indent=2))
        return
    for e in es:
        print(f"word:       {e['word']}\ntype:       {e['type']}\nselma'o:    {e['selmaho']}\n"
              f"definition: {e['definition']}\nnotes:      {e['notes']}\n"
              f"glosswords: {', '.join(e['glosswords'])}\n")


if __name__ == '__main__':
    main()
