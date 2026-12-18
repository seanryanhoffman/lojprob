#!/usr/bin/env python3
"""Translate Lojprob sentences into formulas of probability logic (the core subset of semantics/RULES.md).

Usage:
  python3 semantics/translate.py "SENTENCE" ...       print each sentence's formulas, one line per clause
  python3 semantics/translate.py --linear "SENTENCE"  also print decibel claims as linear inequalities

Input is the camxes parse tree in "JCN" mode (the tree recorded as expect_tree in the test files),
produced by semantics/parse_tree.js. Output is a list of lines, each one clause of the text:

  ASSERT φ    the speaker asserts φ
  ATT φ       the speaker states an attitude (a belief from la'a'o or la'a); φ is not asserted
  EVID k: φ   the speaker marks φ with evidential k (observe, conclude, ...)
  ASK φ       a question; "= ?" marks the number asked for

Formulas: atoms bilma(alis), carvi; terms speaker, listener, alis, "lo zarci", "lo[10] prenu",
"[φ]" (an abstraction); PAST / NOW / FUT; ¬ and ∧; quantifiers "MOST x ∈ lo cipni: vofli(x)";
frequencies "MANY TIMES: φ"; and the probability terms dB[h](φ | ψ), P[h](φ | ψ),
W[h](E ⇒ H vs R | B) and OV[h](E1, E2 ⇒ H vs R), defined in RULES.md.
Anything outside the core subset raises Unsupported with the reason. Standard library only.
"""
import json, math, os, subprocess, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
LEXICON = os.path.join(ROOT, 'lexicon', 'lexicon.json')


class Unsupported(Exception):
    """The sentence uses something outside the translator's core subset."""


class Slip(Exception):
    """The sentence parses but states something incoherent (SPEC.md: a slip the translator reports)."""


# ---- formulas -------------------------------------------------------------------------------

def fmt_num(x):
    if x == '?':
        return '?'
    if isinstance(x, float) and math.isinf(x):
        return '∞' if x > 0 else '-∞'
    if float(x).is_integer():
        return str(int(x))
    return ('%.4f' % x).rstrip('0').rstrip('.')


class F:
    """Base class: every formula and term renders to a canonical string."""
    atomic = True

    def r(self):
        raise NotImplementedError

    def wrap(self):
        return self.r() if self.atomic else '(' + self.r() + ')'

    def __eq__(self, other):
        return type(self) is type(other) and self.r() == other.r()

    def __hash__(self):
        return hash(self.r())

    def __repr__(self):
        return self.r()


class Term(F):
    def __init__(self, s):
        self.s = s

    def r(self):
        return self.s


class LoTerm(F):
    def __init__(self, pred, count=None):
        self.pred, self.count = pred, count

    def r(self):
        return f'lo[{fmt_num(self.count)}] {self.pred}' if self.count is not None else f'lo {self.pred}'


class PropTerm(F):
    def __init__(self, phi):
        self.phi = phi

    def r(self):
        return '[' + self.phi.r() + ']'


class Atom(F):
    def __init__(self, pred, args):
        while args and args[-1] is None:
            args = args[:-1]
        self.pred, self.args = pred, args

    def r(self):
        if not self.args:
            return self.pred
        return self.pred + '(' + ', '.join('_' if a is None else a.r() for a in self.args) + ')'


class Tense(F):
    def __init__(self, op, phi):
        self.op, self.phi = op, phi

    def r(self):
        return f'{self.op} {self.phi.wrap()}'


class Not(F):
    def __init__(self, phi):
        self.phi = phi

    def r(self):
        return '¬' + self.phi.wrap()


class And(F):
    atomic = False

    def __init__(self, parts):
        self.parts = parts

    def r(self):
        return ' ∧ '.join(p.wrap() for p in self.parts)


class Quant(F):
    atomic = False

    def __init__(self, q, var, domain, body):
        self.q, self.var, self.domain, self.body = q, var, domain, body

    def r(self):
        return f'{self.q} {self.var} ∈ {self.domain.r()}: {self.body.r()}'


class Freq(F):
    atomic = False

    def __init__(self, q, phi):
        self.q, self.phi = q, phi

    def r(self):
        return f'{self.q} TIMES: {self.phi.r()}'


def holder_str(h, time):
    return h.r() + (f'@{time}' if time else '')


class Claim(F):
    """A comparison between a probability term and a number: dB, P, W or OV."""
    atomic = False

    def __init__(self, kind, holder, time, args, op, value):
        self.kind, self.holder, self.time, self.args, self.op, self.value = kind, holder, time, args, op, value

    def term(self):
        h = holder_str(self.holder, self.time)
        a = self.args
        if self.kind in ('dB', 'P'):
            inner = a['phi'].r() + (' | ' + a['cond'].r() if a.get('cond') else '')
        elif self.kind == 'W':
            inner = a['e'].r() + ' ⇒ ' + a['h'].r() + (' vs ' + a['rival'].r() if a.get('rival') else '') + \
                (' | ' + a['bg'].r() if a.get('bg') else '')
        else:
            inner = a['e1'].r() + ', ' + a['e2'].r() + ' ⇒ ' + a['h'].r() + (' vs ' + a['rival'].r() if a.get('rival') else '')
        return f'{self.kind}[{h}]({inner})'

    def r(self):
        return f'{self.term()} {self.op} {fmt_num(self.value)}'


class Band(F):
    """dB[h](φ) inside a band (lo, hi); None for an open end."""
    atomic = False

    def __init__(self, holder, phi, lo, hi):
        self.holder, self.phi, self.lo, self.hi = holder, phi, lo, hi

    def r(self):
        t = f'dB[{self.holder.r()}]({self.phi.r()})'
        if self.lo is not None and self.hi is not None:
            return f'{t} ∈ ({fmt_num(self.lo)}, {fmt_num(self.hi)})'
        return f'{t} > {fmt_num(self.lo)}' if self.lo is not None else f'{t} < {fmt_num(self.hi)}'


SPEAKER, LISTENER = Term('speaker'), Term('listener')


# ---- reading the tree -----------------------------------------------------------------------

class Leaf:
    def __init__(self, s):
        self.cls, self.word = s.split(':', 1)

    def __repr__(self):
        return f'{self.cls}:{self.word}'


class Node:
    def __init__(self, label, kids):
        self.label, self.kids = label, kids

    def __repr__(self):
        return f'{self.label}{self.kids}'


def is_label(x):
    return isinstance(x, str) and x.rstrip(':').isupper() and (':' not in x.rstrip(':'))


def build(t):
    """JCN JSON -> Leaf / Node / list (an unlabelled group)."""
    if isinstance(t, str):
        return Leaf(t)
    if t and is_label(t[0]):
        return Node(t[0].rstrip(':'), [build(k) for k in t[1:]])
    return [build(k) for k in t]


def flat(x):
    """Flatten unlabelled groups; keep leaves and labelled nodes."""
    if isinstance(x, list):
        out = []
        for k in x:
            out.extend(flat(k))
        return out
    return [x]


def lexicon_scale():
    with open(LEXICON, encoding='utf8') as f:
        entries = json.load(f)['entries']
    return {e['form']: e for e in entries if e['kind'] == 'convention'}, \
           {e['form']: e for e in entries if e['kind'] == 'word'}


SCALE, WORDS = lexicon_scale()

DIGITS = {'no': 0, 'pa': 1, 're': 2, 'ci': 3, 'vo': 4, 'mu': 5, 'xa': 6, 'ze': 7, 'bi': 8, 'so': 9}
COMPARE = {"su'o": '≥', "su'e": '≤', "za'u": '>', "me'i": '<', "ji'i": '≈'}
QUANT = {"ro": 'ALL', "so'a": 'ALMOST-ALL', "so'e": 'MOST', "so'i": 'MANY', "so'o": 'SEVERAL', "so'u": 'FEW'}
EVIDENTIALS = {"za'a": 'observe', "ja'o": 'conclude', "pe'i": 'opine', "ba'a": 'expect', "su'a": 'generalize',
               "ti'e": 'hearsay', "ka'u": 'cultural', "se'o": 'internal', "ru'a": 'postulate', "ju'a": 'state',
               "ca'e": 'define'}
IGNORED_UI = {"ku'i": 'but', "ji'a": 'also'}  # discursives with no truth-conditional content
PRONOUNS = {'mi': SPEAKER, 'do': LISTENER}
TENSES = {'pu': 'PAST', 'ca': 'NOW', 'ba': 'FUT'}
BELIEF_TIME = {'pu': 'past', 'ca': None, 'ba': 'future'}
PLACES = {'fa': 0, 'fe': 1, 'fi': 2, 'fo': 3, 'fu': 4}


def number(words):
    """PA words -> (op, value). value is a float, or '?' for xo. A bare quantifier gives ('Q', name)."""
    words = list(words)
    op = '='
    if words and words[0] in COMPARE:
        op = COMPARE[words.pop(0)]
        if not words and op == '≥':
            return ('Q', 'AT-LEAST 1')
    if words == ['xo']:
        return (op, '?')
    if len(words) == 1 and words[0] in QUANT and op == '=':
        return ('Q', QUANT[words[0]])
    sign, ipart, frac, in_frac = 1, '', '', False
    for w in words:
        if w == "ni'u":
            sign = -1
        elif w == 'pi':
            in_frac = True
        elif w in DIGITS:
            if in_frac:
                frac += str(DIGITS[w])
            else:
                ipart += str(DIGITS[w])
        else:
            raise Unsupported(f'number word {w}')
    if not ipart and not frac:
        raise Unsupported('empty number')
    return (op, sign * float((ipart or '0') + '.' + (frac or '0')))


def pa_words(items):
    return [x.word for x in items if isinstance(x, Leaf) and x.cls == 'PA']


class Indicators:
    """Indicators found in one place: at the start of a sentence, or after one word."""

    def __init__(self):
        self.exact, self.scale, self.evid, self.xu, self.certain = [], [], [], False, False


def read_indicators(leaves, ind):
    """Consume indicator leaves (UI, CAI, NAI, PA..MAI) into an Indicators object."""
    i = 0
    while i < len(leaves):
        x = leaves[i]
        if x.cls == 'PA':
            j = i
            while j < len(leaves) and leaves[j].cls == 'PA':
                j += 1
            if j < len(leaves) and leaves[j].cls == 'MAI' and leaves[j].word == "la'a'o":
                ind.exact.append(number([l.word for l in leaves[i:j]]))
                i = j + 1
                continue
            raise Unsupported(f'number followed by {leaves[j] if j < len(leaves) else "nothing"}')
        if x.cls == 'UI':
            j = i + 1
            mods = []
            while j < len(leaves) and leaves[j].cls in ('NAI', 'CAI'):
                mods.append(leaves[j].word)
                j += 1
            form = x.word + ''.join(mods)
            if x.word == "la'a":
                if form not in SCALE:
                    raise Unsupported(f'scale form {form}')
                ind.scale.append(form)
            elif x.word == 'xu' and not mods:
                ind.xu = True
            elif x.word == "ju'o" and not mods:
                ind.certain = True
            elif x.word in EVIDENTIALS and not mods:
                ind.evid.append(EVIDENTIALS[x.word])
            elif x.word in IGNORED_UI and not mods:
                pass
            else:
                raise Unsupported(f'indicator {form}')
            i = j
            continue
        raise Unsupported(f'{x} among indicators')
    return ind


def is_indicator_leaf(x):
    return isinstance(x, Leaf) and x.cls in ('UI', 'CAI', 'NAI', 'MAI')


class Ctx:
    def __init__(self, question=False):
        self.question = question
        self.focus = []  # (indicators, focus label) found after words


def sumti(node, ctx):
    """SUMTI node -> ('term', F) or ('quant', name, LoTerm)."""
    items = flat(node.kids)
    words = [x for x in items if not (isinstance(x, Leaf) and x.cls in ('PA', 'MAI', 'UI', 'CAI', 'NAI'))]
    # a free modifier (PA..MAI or UI) after the word puts focus on this sumti
    trail = []
    while items and isinstance(items[-1], Leaf) and (is_indicator_leaf(items[-1]) or
                                                     (items[-1].cls == 'PA' and trail)):
        trail.insert(0, items.pop())
    while items and isinstance(items[-1], Leaf) and items[-1].cls == 'PA' and trail and trail[0].cls == 'MAI':
        trail.insert(0, items.pop())
    if trail:
        ind = read_indicators(trail, Indicators())
        res = sumti(Node('SUMTI', items), ctx)
        ctx.focus.append((ind, res[1].r() if res[0] == 'term' else res[2].r()))
        return res
    first = items[0] if items else None
    if isinstance(first, Leaf) and first.cls == 'KOhA' and len(items) == 1:
        return ('term', PRONOUNS.get(first.word, Term(first.word)))
    if isinstance(first, Leaf) and first.cls == 'LA':
        return ('term', Term(''.join(x.word for x in items[1:] if isinstance(x, Leaf) and x.cls == 'C')))
    if isinstance(first, Leaf) and first.cls == 'PA':
        pas = []
        while items and isinstance(items[0], Leaf) and items[0].cls == 'PA':
            pas.append(items.pop(0).word)
        op, q = number(pas)
        rest = sumti(Node('SUMTI', items), ctx)
        if rest[0] != 'term' or not isinstance(rest[1], LoTerm):
            raise Unsupported('quantifier on a sumti that is not a lo description')
        name = q if op == 'Q' else {'=': 'EXACTLY', '≥': 'AT-LEAST', '≤': 'AT-MOST', '>': 'MORE-THAN',
                                     '<': 'FEWER-THAN', '≈': 'ABOUT'}[op] + ' ' + fmt_num(q)
        return ('quant', name, rest[1])
    if isinstance(first, Leaf) and first.cls == 'LE' and first.word == 'lo':
        rest = items[1:]
        count = None
        if rest and isinstance(rest[0], Leaf) and rest[0].cls == 'PA':
            pas = []
            while rest and isinstance(rest[0], Leaf) and rest[0].cls == 'PA':
                pas.append(rest.pop(0).word)
            op, count = number(pas)
            if op != '=':
                raise Unsupported('inner quantifier with a comparison')
        if len(rest) != 1 or not isinstance(rest[0], Node) or rest[0].label != 'SELBRI':
            raise Unsupported('lo with something other than one selbri')
        sel = flat(rest[0].kids)
        if isinstance(sel[0], Leaf) and sel[0].cls == 'NU':
            if sel[0].word not in ('nu', "du'u"):
                raise Unsupported(f'abstraction {sel[0].word}')
            body = [x for x in sel[1:] if not (isinstance(x, Leaf) and x.cls == 'KEI')]
            if len(body) != 1 or not isinstance(body[0], Node) or body[0].label != 'BRIDI':
                raise Unsupported('abstraction without one bridi')
            return ('term', PropTerm(bridi(body[0], Ctx())))
        if len(sel) == 1 and isinstance(sel[0], Leaf) and sel[0].cls in ('G', 'L'):
            return ('term', LoTerm(sel[0].word, count))
        raise Unsupported('lo with a complex selbri')
    raise Unsupported(f'sumti {items}')


def selbri(node, ctx):
    """SELBRI node -> dict(neg, tense, freq, main) where main is ('brivla', word) or ('moi', word, op, value)."""
    out = {'neg': False, 'tense': None, 'freq': None, 'main': None}

    def walk(n):
        items = flat(n.kids) if isinstance(n, Node) else flat(n)
        i = 0
        while i < len(items):
            x = items[i]
            if isinstance(x, Node) and x.label == 'SELBRI':
                walk(x)
            elif x.cls == 'NA':
                out['neg'] = not out['neg']
            elif x.cls == 'PU':
                out['tense'] = x.word
            elif x.cls == 'PA':
                j = i
                while j < len(items) and isinstance(items[j], Leaf) and items[j].cls == 'PA':
                    j += 1
                nxt = items[j] if j < len(items) else None
                words = [l.word for l in items[i:j]]
                if isinstance(nxt, Leaf) and nxt.cls == 'MOI':
                    if out['main']:
                        raise Unsupported('tanru')
                    op, v = number(words)
                    out['main'] = ('moi', nxt.word, op, v)
                elif isinstance(nxt, Leaf) and nxt.cls == 'ROI':
                    op, v = number(words)
                    out['freq'] = v if op == 'Q' else {'=': 'EXACTLY', '≥': 'AT-LEAST', '≤': 'AT-MOST'}.get(op, op) + ' ' + fmt_num(v)
                elif isinstance(nxt, Leaf) and nxt.cls == 'MAI':
                    ind = read_indicators(items[i:j + 1], Indicators())
                    ctx.focus.append((ind, out['main'][1] if out['main'] else '?'))
                else:
                    raise Unsupported(f'number in selbri before {nxt}')
                i = j
            elif x.cls in ('G', 'L'):
                if out['main']:
                    raise Unsupported('tanru')
                out['main'] = ('brivla', x.word)
            elif x.cls in ('UI', 'CAI', 'NAI'):
                j = i
                while j < len(items) and isinstance(items[j], Leaf) and items[j].cls in ('UI', 'CAI', 'NAI'):
                    j += 1
                ctx.focus.append((read_indicators(items[i:j], Indicators()), out['main'][1] if out['main'] else '?'))
                i = j - 1
            else:
                raise Unsupported(f'{x} in selbri')
            i += 1

    walk(node)
    if not out['main']:
        raise Unsupported('selbri without a main word')
    return out


def places_of(items, ctx):
    """Sumti items with FA tags -> list of 5 places (None if empty)."""
    places, pos, i = [None] * 5, 0, 0
    while i < len(items):
        x = items[i]
        if isinstance(x, Leaf) and x.cls == 'FA':
            pos = PLACES[x.word]
        elif isinstance(x, Node) and x.label == 'SUMTI':
            if places[pos] is not None:
                raise Unsupported('two sumti in one place')
            places[pos] = sumti(x, ctx)
            pos += 1
        elif isinstance(x, Leaf) and x.cls in ('CU', 'VAU'):
            pass
        else:
            raise Unsupported(f'{x} among sumti')
        i += 1
    return places


def prop_of(place):
    if place is None:
        return None
    if place[0] != 'term' or not isinstance(place[1], PropTerm):
        raise Unsupported('a probability word needs an abstraction (lo nu / lo du\'u) here')
    return place[1].phi


def holder_of(place, ctx, question_number):
    if place is not None:
        if place[0] != 'term':
            raise Unsupported('quantified holder')
        return place[1]
    return LISTENER if (ctx.question or question_number) else SPEAKER


def one_bridi(sel, places, ctx):
    """One selbri with its places -> formula."""
    tense, neg = sel['tense'], sel['neg']
    main = sel['main']
    if main[0] == 'moi':
        _, word, op, v = main
        q = v == '?'
        time = BELIEF_TIME.get(tense) if tense else None
        if word in ("cu'o'o", "cu'o"):
            if word == "cu'o" and v != '?' and not (0 <= v <= 1):
                raise Slip(f"probability {fmt_num(v)} with cu'o is impossible (dropped 'o of cu'o'o?)")
            f = Claim('dB' if word == "cu'o'o" else 'P', holder_of(places[2], ctx, q), time,
                      {'phi': prop_of(places[0]), 'cond': prop_of(places[1])}, op, v)
        elif word == "ja'o'o":
            f = Claim('W', holder_of(None, ctx, q), time,
                      {'e': prop_of(places[0]), 'h': prop_of(places[1]), 'rival': prop_of(places[2]),
                       'bg': prop_of(places[3])}, op, v)
        elif word == "ku'a'o":
            f = Claim('OV', holder_of(None, ctx, q), time,
                      {'e1': prop_of(places[0]), 'e2': prop_of(places[1]), 'h': prop_of(places[2]),
                       'rival': prop_of(places[3])}, op, v)
        else:
            raise Unsupported(f'MOI word {word}')
        if any(a is None for k, a in f.args.items() if k in ('phi', 'e', 'h', 'e1', 'e2')):
            raise Unsupported(f'{word} with a required place empty')
        return Not(f) if neg else f
    quant = [(i, p) for i, p in enumerate(places) if p is not None and p[0] == 'quant']
    if len(quant) > 1:
        raise Unsupported('more than one quantified sumti')
    args = [None if p is None else (Term('x') if p[0] == 'quant' else p[1]) for p in places]
    f = Atom(main[1], args)
    if neg:
        f = Not(f)
    if tense:
        f = Tense(TENSES[tense], f)
    if sel['freq']:
        f = Freq(sel['freq'], f)
    if quant:
        _, (_, name, dom) = quant[0]
        f = Quant(name, 'x', dom, f)
    return f


def bridi(node, ctx):
    """BRIDI node -> formula (afterthought gi'e gives a conjunction)."""
    items = flat(node.kids)
    tails, head, cur = [], [], None
    for x in items:
        if isinstance(x, Node) and x.label == 'SELBRI':
            cur = [x, []]
            tails.append(cur)
        elif isinstance(x, Leaf) and x.cls == 'GIhA':
            if x.word != "gi'e":
                raise Unsupported(f'connective {x.word}')
            cur = None
        elif cur is None:
            head.append(x)
        else:
            cur[1].append(x)
    if not tails:
        raise Unsupported('bridi without a selbri')
    parts = []
    for sel_node, after in tails:
        sel = selbri(sel_node, ctx)
        places = places_of(head + after, ctx)  # with no sumti before the selbri, the first after it is x1
        parts.append(one_bridi(sel, places, ctx))
    return parts[0] if len(parts) == 1 else And(parts)


# ---- sentences and texts --------------------------------------------------------------------

KNOWLEDGE_UI = ("la'a",)


def split_sentences(top):
    """Top-level items -> list of (indicator leaves, BRIDI node)."""
    items = flat(top)
    sentences, cur = [], []
    for x in items:
        if isinstance(x, Leaf) and x.cls == 'I':
            if cur:
                sentences.append(cur)
            cur = []
        elif isinstance(x, Leaf) and x.cls == 'JA' and not cur:
            if x.word != 'je':
                raise Unsupported(f'sentence connective i{x.word}')
        else:
            cur.append(x)
    if cur:
        sentences.append(cur)
    out = []
    for s in sentences:
        bridis = [x for x in s if isinstance(x, Node) and x.label == 'BRIDI']
        rest = [x for x in s if not (isinstance(x, Node) and x.label == 'BRIDI')]
        if len(bridis) != 1 or any(not isinstance(x, Leaf) for x in rest):
            raise Unsupported('sentence that is not one bridi with indicators')
        if s.index(bridis[0]) != len(s) - 1:
            raise Unsupported('indicator after the bridi at text level')
        out.append((rest, bridis[0]))
    return out


class Clause:
    """One clause of a text: kind is ASSERT, ATT, EVID or ASK; formula is an F."""

    def __init__(self, kind, formula, evid=None, focus=None):
        self.kind, self.formula, self.evid, self.focus = kind, formula, evid, focus

    def r(self):
        if self.kind == 'EVID':
            return f'EVID {self.evid}: {self.formula.r()}'
        return f'{self.kind} {self.formula.r()}' + (f' {{focus: {self.focus}}}' if self.focus else '')


def sentence_clauses(phi, ind, focus=None):
    out = []
    if len({v for op, v in ind.exact if op == '='}) > 1:
        raise Slip("two different exact numbers on one claim")
    for form in ind.scale:
        band = SCALE[form]['anchor']['band']
        for op, v in ind.exact:
            if op == '=' and v != '?' and not ((band['min'] is None or band['min'] < v) and
                                               (band['max'] is None or v < band['max'])):
                raise Slip(f"{form} and {fmt_num(v)} la'a'o disagree")
    if any(v == '?' for _, v in ind.exact):
        out.append(Clause('ASK', Claim('dB', LISTENER, None, {'phi': phi}, '=', '?')))
    elif ind.xu:
        out.append(Clause('ASK', phi))
    elif ind.exact:  # SPEC 5: with an exact number, a rough la'a word only adds emphasis
        out += [Clause('ATT', Claim('dB', SPEAKER, None, {'phi': phi}, op, v), focus=focus) for op, v in ind.exact]
    elif ind.scale:
        for form in ind.scale:
            b = SCALE[form]['anchor']['band']
            out.append(Clause('ATT', Band(SPEAKER, phi, b['min'], b['max']), focus=focus))
    elif any(isinstance(c, Claim) and c.value == '?' for c in claims_in(phi)):
        out.append(Clause('ASK', phi))
    else:
        out.append(Clause('ASSERT', phi))
    if ind.certain:
        out.append(Clause('ATT', Claim('dB', SPEAKER, None, {'phi': phi}, '=', float('inf'))))
    out += [Clause('EVID', phi, evid=k) for k in ind.evid]
    return out


def claims_in(f):
    if isinstance(f, Claim):
        return [f]
    if isinstance(f, Not):
        return claims_in(f.phi)
    if isinstance(f, And):
        return [c for p in f.parts for c in claims_in(p)]
    return []


def clauses(tree):
    """A JCN parse tree (nested lists) -> list of Clause."""
    if tree is None:
        raise Unsupported('does not parse')
    top = build(tree)
    items = flat(top)
    leading_i = bool(items) and isinstance(items[0], Leaf) and items[0].cls == 'I'
    sentences = split_sentences(top)
    out, prevailing = [], []
    for n, (leaves, b) in enumerate(sentences):
        if n == 0 and not leading_i:
            # SPEC 5: la'a and la'a'o (and xu) at the start of a text cover the first sentence only;
            # evidentials there colour the whole text, as the CLL says of text-initial indicators.
            # After a leading .i they are ordinary sentence indicators.
            prevailing = [EVIDENTIALS[l.word] for l in leaves if l.cls == 'UI' and l.word in EVIDENTIALS]
        ind = read_indicators(leaves, Indicators())
        if n > 0:
            ind.evid = [k for k in prevailing if k not in ind.evid] + ind.evid
        ctx = Ctx(question=ind.xu)
        phi = bridi(b, ctx)
        if ctx.focus:
            if ind.exact or ind.scale or ind.xu:
                raise Unsupported('indicators both on the sentence and on a word')
            for fi, label in ctx.focus:
                fi.evid = ind.evid
                out += sentence_clauses(phi, fi, focus=label)
            continue
        out += sentence_clauses(phi, ind)
    return out


def translate_tree(tree):
    """A JCN parse tree (nested lists) -> list of clause lines."""
    return [c.r() for c in clauses(tree)]


def parse_trees(texts):
    """Run the Lojprob parser on texts; returns JCN trees (or None)."""
    out = subprocess.run(['node', os.path.join(ROOT, 'semantics', 'parse_tree.js')],
                         input=json.dumps(texts), capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def translate(text):
    return translate_tree(parse_trees([text])[0])


# ---- linear form (Fagin–Halpern–Megiddo) ----------------------------------------------------

def linear_of(c):
    """A dB claim with a number -> the same claim as a linear inequality between probabilities:
    dB[h](φ | ψ) op n  ⇔  P[h](φ ∧ ψ) − 10^(n/10)·P[h](¬φ ∧ ψ) op 0. ¬ and ∧ carry over. None if the
    formula has no such claim (or uses ≈, which has no exact linear form)."""
    if isinstance(c, Not):
        inner = linear_of(c.phi)
        return f'¬({inner})' if inner else None
    if isinstance(c, And):
        parts = [linear_of(p) for p in c.parts]
        return ' ∧ '.join(f'({p})' for p in parts) if all(parts) else None
    if not isinstance(c, Claim) or c.kind != 'dB' or c.value == '?' or c.op == '≈':
        return None
    k = 10 ** (c.value / 10)
    phi, cond = c.args['phi'], c.args.get('cond')
    h = holder_str(c.holder, c.time)
    a = And([phi, cond]) if cond else phi
    b = And([Not(phi), cond]) if cond else Not(phi)
    return f'P[{h}]({a.r()}) − {k:.4g}·P[{h}]({b.r()}) {c.op} 0'


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    lin = '--linear' in argv
    texts = [a for a in argv if a != '--linear']
    if not texts:
        print(__doc__)
        return 2
    status = 0
    for text, tree in zip(texts, parse_trees(texts)):
        print(text)
        try:
            for line in translate_tree(tree):
                print('  ' + line)
            if lin:
                for f in formulas(tree):
                    l = linear_of(f)
                    if l:
                        print('  linear: ' + l)
        except (Unsupported, Slip) as e:
            print(f'  {type(e).__name__.upper()}: {e}')
            status = 1
    return status


def formulas(tree):
    """The content formula of each sentence (before ASSERT / ATT / ASK is decided)."""
    out = []
    for leaves, b in split_sentences(build(tree)):
        ind = read_indicators(leaves, Indicators())
        out.append(bridi(b, Ctx(question=ind.xu)))
    return out


if __name__ == '__main__':
    sys.exit(main())
