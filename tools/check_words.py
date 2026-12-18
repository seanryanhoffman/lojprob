#!/usr/bin/env python3
"""Check that Lojprob's new words (or candidate words) are free and don't sound like existing words.

Usage:
  python3 tools/check_words.py                       check the approved words in lexicon/lexicon.json
  python3 tools/check_words.py WORD... --slot MOI    check candidates for a word class (selma'o)
Options:
  --live      also look each word up in the live dictionary (lensisku); needs network
  --record    with --live: save the result to tools/data/live-check.json
  --refresh   re-download the cmavo snapshot (tools/data/cmavo-snapshot.json) from lensisku

Rules (a "clash" fails the check; a "warning" is printed for a human to judge):
  clash   the word is taken (in the snapshot, or on the live dictionary with --live)
  clash   it is not shaped like an experimental cmavo (CLL ch. 4: three or more vowels, or a CVV
          word starting with x)
  clash   it equals an existing cmavo once apostrophes are ignored
  clash   it is one letter (added, dropped or changed, apostrophes included) from an existing cmavo
          in the same word class, from a probability word, or from another Lojprob word: a
          mishearing would still parse and change the meaning
  warning it differs from any other cmavo by one "too similar" consonant (the table the CLL used
          to keep gismu apart, ch. 4 section on gismu creation: b/p/v, c/j/s/z, d/t, f/p/v,
          g/k/x, l/r, m/n)
  info    other one-letter neighbours outside the word class are listed but are normal in Lojban
          (la'a, le'a and li'a are all different words)

Exit status: 0 no clash, 1 a clash, 2 the live dictionary could not be reached.
Standard library only.
"""
import argparse, datetime, json, os, re, sys, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT = os.path.join(HERE, 'data', 'cmavo-snapshot.json')
LIVE_RECORD = os.path.join(HERE, 'data', 'live-check.json')
LEXICON = os.path.join(HERE, '..', 'lexicon', 'lexicon.json')  # the single source of the word list
API = 'https://lensisku.lojban.org/api/jbovlaste/valsi/{}/definitions'
EXPORT = 'https://lensisku.lojban.org/api/export/cached/en/xml?positive_scores_only=false'
USER_AGENT = 'lojprob-word-check/1.0'  # lensisku refuses Python's default user agent
CMAVO_TYPES = {'cmavo', 'experimental cmavo', 'obsolete cmavo'}

# Existing words about probability, belief or evidence (docs/research-notes.md). A new word one
# letter from any of these is too easy to confuse, whatever its word class.
PROBABILITY_WORDS = {"la'a", "ju'o", "ia", "cu'o", "cu'oi'e", "mu'ei", "lai'a", "ba'ai", "lau'au",
                     "mu'au", "ni'i'e", "ma'au", "la'u'i", "ri'ai", "pe'au"}

SIMILAR = {'b': 'pv', 'c': 'js', 'd': 't', 'f': 'pv', 'g': 'kx', 'j': 'cz', 'k': 'gx', 'l': 'r',
           'm': 'n', 'n': 'm', 'p': 'bf', 'r': 'l', 's': 'cz', 't': 'd', 'v': 'bf', 'x': 'gk',
           'z': 'js'}

C, V = '[bcdfgjklmnprstvxz]', '(?:ai|ei|oi|au|[aeiou])'
CMAVO_SHAPE = re.compile(rf"^{C}{V}(?:'{V})*$")


def is_experimental_shape(w):
    """Experimental cmavo per CLL ch. 4: three or more vowels, or CVV starting with x."""
    if not CMAVO_SHAPE.match(w):
        return False
    vowels = len(re.findall('[aeiou]', w))
    return vowels >= 3 or (w[0] == 'x' and "'" not in w and vowels == 2)


def one_letter(a, b):
    """Describe how b differs from a by one letter, or None if it differs by more."""
    if a == b or abs(len(a) - len(b)) > 1:
        return None
    if len(a) == len(b):
        diff = [i for i in range(len(a)) if a[i] != b[i]]
        return ('change', a[diff[0]], b[diff[0]]) if len(diff) == 1 else None
    short, long_ = (a, b) if len(a) < len(b) else (b, a)
    for i in range(len(long_)):
        if long_[:i] + long_[i + 1:] == short:
            return ('add/drop', long_[i], long_[i])
    return None


def load_snapshot():
    with open(SNAPSHOT, encoding='utf8') as f:
        return json.load(f)


def load_words():
    """The Lojprob words (entries of kind "word") from lexicon/lexicon.json."""
    with open(LEXICON, encoding='utf8') as f:
        return [e for e in json.load(f)['entries'] if e['kind'] == 'word']


def check(word, slot, snapshot, others=()):
    """Return (clashes, warnings, info) for one word. others: the other Lojprob words."""
    entries = {}  # word -> its entries; a word can be listed more than once, in different classes
    for e in snapshot['entries']:
        entries.setdefault(e['w'], []).append(e)
    clashes, warnings, info = [], [], []
    if word in entries:
        e = entries[word][0]
        clashes.append(f"taken in the dictionary snapshot ({e['type']}, {e['selmaho'] or 'no word class'})")
    if not is_experimental_shape(word):
        clashes.append('not shaped like an experimental cmavo (needs three or more vowels, or xVV)')
    for other in others:
        if other != word and one_letter(word, other):
            clashes.append(f'one letter from the Lojprob word {other}')
    for w, es in entries.items():
        if w == word:
            continue
        if w.replace("'", '') == word.replace("'", ''):
            clashes.append(f'same as {w} apart from apostrophes')
            continue
        d = one_letter(word, w)
        if not d:
            continue
        classes = {(e['selmaho'] or '').upper().rstrip('*') for e in es}
        label = '/'.join(sorted(c for c in classes if c)) or es[0]['type']
        same_slot = slot.upper() in classes
        if same_slot or w in PROBABILITY_WORDS:
            why = f'same word class {slot}' if same_slot else 'a probability word'
            clashes.append(f'one letter from {w} ({why})')
        elif d[0] == 'change' and d[2] in SIMILAR.get(d[1], ''):
            warnings.append(f"sounds like {w} ({d[1]}/{d[2]}, {label})")
        else:
            info.append(w)
    return clashes, warnings, info


def live_lookup(word):
    """Return ('free', None), ('taken', summary) or ('unknown', reason)."""
    req = urllib.request.Request(API.format(urllib.parse.quote(word)), headers={'User-Agent': USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            rows = json.load(r)
        first = rows[0] if rows else {}
        return 'taken', f"{first.get('type_name')}, {first.get('selmaho')}, by {first.get('username')}: {(first.get('definition') or '')[:80]}"
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf8', 'replace')
        if e.code == 404 and 'not found' in body.lower():
            return 'free', None
        return 'unknown', f'HTTP {e.code}: {body[:80]}'
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return 'unknown', str(e)


def refresh():
    req = urllib.request.Request(EXPORT, headers={'User-Agent': USER_AGENT})
    with urllib.request.urlopen(req, timeout=120) as r:
        root = ET.parse(r).getroot()
    entries = []
    for e in root.find('entries'):
        w, t = e.findtext('word'), e.findtext('type')
        if t in CMAVO_TYPES and w and ' ' not in w:
            entries.append({'w': w, 'type': t, 'selmaho': e.findtext('selmaho') or ''})
    entries = sorted({json.dumps(e, sort_keys=True) for e in entries})  # drop exact duplicates
    entries = sorted((json.loads(e) for e in entries), key=lambda e: (e['w'], e['type'], e['selmaho']))
    snap = {'source': EXPORT, 'fetched': datetime.date.today().isoformat(),
            'note': 'Single-word cmavo (official, experimental, obsolete) from the full English export, '
                    'including low-scored entries. Words defined only in other languages are missing: '
                    'the --live check covers those.',
            'entries': entries}
    with open(SNAPSHOT, 'w', encoding='utf8') as f:
        json.dump(snap, f, indent=0, ensure_ascii=False)
        f.write('\n')
    print(f'snapshot: {len(entries)} entries, fetched {snap["fetched"]}')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('words', nargs='*')
    ap.add_argument('--slot', help="word class (selma'o) for candidate words, e.g. MOI or MAI")
    ap.add_argument('--live', action='store_true')
    ap.add_argument('--record', action='store_true')
    ap.add_argument('--refresh', action='store_true')
    a = ap.parse_args(argv)
    if a.refresh:
        refresh()
    snapshot = load_snapshot()
    approved = load_words()
    if a.words:
        if not a.slot:
            ap.error('--slot is needed with candidate words')
        todo = [(w, a.slot) for w in a.words]
    else:
        todo = [(w['form'], w['selmaho']) for w in approved]
    others = [w['form'] for w in approved]
    print(f"snapshot: {len({e['w'] for e in snapshot['entries']})} cmavo, fetched {snapshot['fetched']}")
    status, record = 0, []
    for word, slot in todo:
        clashes, warnings, info = check(word, slot, snapshot, others)
        live = None
        if a.live:
            live = live_lookup(word)
            if live[0] == 'taken':
                clashes.append(f'taken on the live dictionary ({live[1]})')
            elif live[0] == 'unknown' and status == 0:
                status = 2
        verdict = 'CLASH' if clashes else 'ok'
        print(f'{verdict:5} {word} ({slot})' + (f'  live: {live[0]}' if live else ''))
        for c in clashes:
            print(f'      clash: {c}')
        for w in warnings:
            print(f'      warning: {w}')
        if info:
            print(f"      one-letter neighbours outside {slot} (normal): {', '.join(sorted(info))}")
        if live and live[0] == 'unknown':
            print(f'      live check failed: {live[1]}')
        if clashes:
            status = 1
        record.append({'word': word, 'slot': slot, 'live': live[0] if live else None,
                       'clashes': clashes, 'warnings': warnings})
    if a.live and a.record:
        with open(LIVE_RECORD, 'w', encoding='utf8') as f:
            json.dump({'checked': datetime.date.today().isoformat(), 'api': API, 'results': record},
                      f, indent=1, ensure_ascii=False)
            f.write('\n')
        print(f'recorded in {os.path.relpath(LIVE_RECORD)}')
    return status


if __name__ == '__main__':
    sys.exit(main())
