#!/usr/bin/env python3
"""Lojprob trap checker: flags sentences that parse but probably don't mean what the writer meant,
and gives a hint when a sentence doesn't parse. It covers the traps recorded in
docs/research-notes.md and the trap sentences in tests/grammar/cases.json and corpus/corpus.json.

  python3 tools/lint.py "la .bob. ba klama ci la'a'o" "ci la'a ba carvi"
  python3 tools/lint.py --file passage.txt        one text per non-empty line

A finding is a hint, not a verdict: a few of the patterns can be meant. Exit code 1 if any text has
a finding, else 0. Needs build/lojprob.js (bash scripts/build-parser.sh).
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(ROOT, 'semantics'))
import translate as T  # noqa: E402

LEX = json.load(open(os.path.join(ROOT, 'lexicon', 'lexicon.json'), encoding='utf8'))['entries']
WORDS = {e['form']: e for e in LEX if e['kind'] == 'word'}           # la'a'o cu'o'o ja'o'o ku'a'o
NEW_MOI = {f for f, e in WORDS.items() if e['selmaho'] == 'MOI'}
DROPPED = {e['base']['form']: f for f, e in WORDS.items()}            # la'a -> la'a'o, ...
PLACEHOLDERS = {"lei'a": "la'a'o", "cu'o'e": "cu'o'o", "jei'e": "ja'o'o", "nu'ei": "ku'a'o"}
ROUGH = re.compile(r"^la'a(nai)?(cai|sai|ru'e|cu'i)?$")
_snap = json.load(open(os.path.join(HERE, 'data', 'cmavo-snapshot.json'), encoding='utf8'))['entries']
PA = sorted({e['w'] for e in _snap if e['selmaho'].startswith('PA') and e['type'] == 'cmavo'}, key=len, reverse=True)


def pa_parts(tok):
    """Split a token into number words (PA cmavo), or None if it isn't made only of them."""
    if not tok:
        return []
    for p in PA:
        if tok.startswith(p):
            rest = pa_parts(tok[len(p):])
            if rest is not None:
                return [p] + rest
    return None


def is_number(tok):
    return bool(pa_parts(tok))


def sentences(text):
    """Text -> list of token lists, split at .i (and .ije etc.)."""
    toks = [t.lstrip('.').lower() for t in text.split()]
    out, cur = [], []
    for t in toks:
        if t == 'i' or re.fullmatch(r'i(je|ja|jo|ju)', t):
            if cur:
                out.append(cur)
            cur = []
        else:
            cur.append(t)
    if cur:
        out.append(cur)
    return out


def token_findings(text):
    found = []
    for s in sentences(text):
        last = s[-1] if s else ''
        if len(s) > 1 and (last == "la'a'o" or ROUGH.match(last)):
            j = len(s) - 2
            while last == "la'a'o" and j > 0 and is_number(s[j]):
                j -= 1
            word = s[j] if j >= 0 and not (last == "la'a'o" and is_number(s[j])) else ''
            if word:
                found.append(('end-indicator', f"`{' '.join(s[j + 1:])}` at the end covers only the word before "
                              f"it (`{word}`), not the claim. Put it at the start of the sentence."))
        for i, t in enumerate(s):
            prev = s[i - 1] if i else ''
            if t in DROPPED and is_number(prev):
                if t == "cu'o":
                    parts = pa_parts(prev)
                    if parts[0] != 'pi' and prev not in ('no', 'pa'):
                        found.append(('dropped-o', f"`{prev} cu'o` is a probability above 1. "
                                      f"For decibans use `{prev} cu'o'o`."))
                else:
                    found.append(('dropped-o', f"`{prev} {t}` without the final 'o: did you mean `{prev} {DROPPED[t]}`? "
                                  f"As written, `{prev}` is a count and `{t}` is the plain Lojban word."))
            parts = pa_parts(t)
            if t.endswith('zo') and len(t) > 2 and pa_parts(t[:-2]):
                found.append(('zo-in-number', f"`{t}`: `zo` is not zero (that's `no`); `zo` quotes the next word. "
                              f"Did you mean `{t[:-2]}no`?"))
            elif t == 'zo' and is_number(prev):
                found.append(('zo-in-number', f"`{prev} zo`: `zo` is not zero (that's `no`); it quotes the next word."))
            if parts and parts[0] == 'pi' and i + 1 < len(s) and s[i + 1] in ("cu'o'o", "la'a'o"):
                found.append(('fraction-decibans', f"`{t} {s[i + 1]}` is under 1 dB, barely above even odds. "
                              f"For a probability like 0.8, use `{t} cu'o`."))
            if t in PLACEHOLDERS:
                found.append(('placeholder', f"`{t}` was a draft name; the word is `{PLACEHOLDERS[t]}`."))
            if t in WORDS and not is_number(prev):
                nxt = s[i + 1] if i + 1 < len(s) else ''
                where = f" The number goes before it, not after (`{nxt} {t}`)." if is_number(nxt) else ''
                found.append(('no-number', f"`{t}` needs a number right before it.{where}"))
        if 'sei' in s and "se'u" not in s:
            k = s.index('sei')
            moi = [j for j in range(k, len(s)) if s[j] in NEW_MOI]
            if moi and moi[0] + 1 < len(s):
                found.append(('sei-no-sehu', f"After `sei ... {s[moi[0]]}`, the rest (`{' '.join(s[moi[0] + 1:])}`) "
                              f"is swallowed into the side comment. Close it with `se'u`."))
        if "ku'a'o" in s and 'e' in s:
            found.append(('overlap-with-e', "`.e` in a `ku'a'o` sentence splits it into two overlap claims. "
                          "To overlap with clues already counted, join them inside one `lo nu` with `gi'e`."))
    return found


def is_abstraction(node):
    """A SUMTI made of lo/le + an abstraction (nu, du'u, ...)."""
    items = T.flat(node.kids)
    sel = [x for x in items if isinstance(x, T.Node) and x.label == 'SELBRI']
    if not sel:
        return None
    first = T.flat(sel[0].kids)
    if first and isinstance(first[0], T.Leaf) and first[0].cls == 'NU':
        return sel[0]
    return None


def walk(x):
    if isinstance(x, list):
        for k in x:
            yield from walk(k)
    elif isinstance(x, T.Node):
        yield x
        yield from walk(x.kids)


def tree_findings(tree):
    """Missing kei: an abstraction in a place of cu'o'o / ja'o'o / ku'a'o swallowed what should be
    the next place of the outer word (another abstraction, or a place tagged fi/fo/fu)."""
    found = []
    for b in walk(T.build(tree)):
        if b.label != 'BRIDI':
            continue
        items = T.flat(b.kids)
        sel = [x for x in items if isinstance(x, T.Node) and x.label == 'SELBRI']
        moi = [lf.word for lf in T.flat(sel[0].kids) if isinstance(lf, T.Leaf) and lf.cls == 'MOI'] if sel else []
        if not moi or moi[0] not in NEW_MOI:
            continue
        for su in [x for x in walk(items) if isinstance(x, T.Node) and x.label == 'SUMTI']:
            ab = is_abstraction(su)
            if ab is None:
                continue
            inner = [x for x in T.flat(ab.kids) if isinstance(x, T.Node) and x.label == 'BRIDI']
            if not inner or any(isinstance(x, T.Leaf) and x.cls == 'KEI' for x in T.flat(ab.kids)):
                continue
            parts = T.flat(inner[0].kids)
            isel = [i for i, x in enumerate(parts) if isinstance(x, T.Node) and x.label == 'SELBRI']
            if not isel:
                continue
            after = T.flat(parts[isel[0] + 1:])
            # A selbri may wrap its trailing places in its own group; look one level into them too.
            after = [y for x in after for y in ([x] if not isinstance(x, list) else T.flat(x))]
            for j, x in enumerate(after):
                tagged = isinstance(x, T.Leaf) and x.cls == 'FA' and x.word in ('fi', 'fo', 'fu')
                if tagged or (isinstance(x, T.Node) and x.label == 'SUMTI' and is_abstraction(x) is not None):
                    found.append(('missing-kei', f"A `lo nu` inside the `{moi[0]}` sentence took the next place "
                                  f"as its own. If that place belongs to `{moi[0]}`, close the `lo nu` with `kei`."))
                    break
    seen, out = set(), []
    for f in found:
        if f not in seen:
            seen.add(f)
            out.append(f)
    return out


def close(a, b):
    """One letter changed."""
    return len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1


def no_parse_hints(text):
    hints = []
    for s in sentences(text):
        if len(s) >= 2 and is_number(s[0]) and s[1] in NEW_MOI:
            hints.append(('wrong-role', f"`{s[1]}` is a predicate (selbri), not a sentence opener. "
                          f"To give your own belief up front, use `{s[0]} la'a'o`."))
        if len(s) >= 3 and s[-1] == "la'a'o" and is_number(s[-2]) and 'cu' in s:
            hints.append(('wrong-role', f"`la'a'o` can't be the predicate. To say the event has these odds, "
                          f"use `{s[-2]} cu'o'o`."))
        for t in s:
            near = [w for w in WORDS if close(t, w)]
            if t not in WORDS and t not in PLACEHOLDERS and near:
                hints.append(('spelling', f"`{t}`: did you mean `{near[0]}`?"))
    return hints


def lint(texts):
    """List of texts -> list of lists of (rule, message)."""
    trees = T.parse_trees(texts)
    results = []
    for text, tree in zip(texts, trees):
        found = token_findings(text)
        if tree is None:
            found = [('no-parse', 'Does not parse.')] + [f for f in found if f[0] != 'end-indicator']
            found += no_parse_hints(text)
        else:
            found += tree_findings(tree)
            try:
                T.translate_tree(tree)
            except T.Slip as e:
                found.append(('slip', f'Incoherent: {e}.'))
            except T.Unsupported:
                pass
        results.append(found)
    return results


def main(argv):
    if '--file' in argv:
        with open(argv[argv.index('--file') + 1], encoding='utf8') as f:
            texts = [line.strip() for line in f if line.strip()]
    else:
        texts = [a for a in argv if not a.startswith('--')]
    if not texts:
        print(__doc__.strip())
        return 2
    bad = 0
    for text, found in zip(texts, lint(texts)):
        print(text)
        if not found:
            print('  ok')
        for rule, msg in found:
            print(f'  {rule}: {msg}')
        bad |= bool(found)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
