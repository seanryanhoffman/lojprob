#!/usr/bin/env python3
"""A small finite-model checker for the translator's formulas (semantics/RULES.md, section 6).

A model is a dict (or JSON file):
  {"actual": "w1",
   "worlds": {"w1": {"facts": ["bilma(alis)", "FUT carvi"], "ext": {"cipni": ["a", "b"], "vofli": ["a"]}},
              "w2": {...}},
   "measures": {"speaker": {"w1": 0.25, "w2": 0.75}, "listener": {...}, "speaker@past": {...}}}

facts lists the closed formulas without ¬ or ∧ (atoms, tensed atoms, frequencies) true in that world,
written as the translator writes them. ext gives the members of a predicate for quantifiers. A
measure is a holder's probability over worlds (it needn't sum to 1; it is normalised).

check(model, clause) -> True, False or None (not decided: questions, evidentials, vague quantifiers).
ASSERT clauses are evaluated in the actual world; probability claims and ATT clauses use the
holder's measure. Standard library only.
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import translate as T  # noqa: E402

EPS = 1e-9
VAGUE = {'ALMOST-ALL', 'MANY', 'SEVERAL', 'FEW'}


class Undecided(Exception):
    pass


def truth(model, world, f):
    if isinstance(f, T.Not):
        return not truth(model, world, f.phi)
    if isinstance(f, T.And):
        return all(truth(model, world, p) for p in f.parts)
    if isinstance(f, (T.Claim, T.Band)):
        return claim_truth(model, f)
    if isinstance(f, T.Quant):
        return quant_truth(model, world, f)
    w = model['worlds'][world]
    if f.r() in w.get('facts', []):
        return True
    if isinstance(f, T.Atom) and len(f.args) == 1 and f.args[0] is not None:
        return f.args[0].r() in w.get('ext', {}).get(f.pred, [])
    return False


def quant_truth(model, world, q):
    dom = model['worlds'][world].get('ext', {}).get(q.domain.pred, [])
    if q.domain.count is not None and len(dom) != q.domain.count:
        return False
    n = sum(1 for d in dom if truth(model, world, substitute(q.body, q.var, d)))
    name, _, k = q.q.partition(' ')
    if name in VAGUE:
        raise Undecided(f'{name} is vague')
    if name == 'ALL':
        return n == len(dom)
    if name == 'MOST':
        return n > len(dom) / 2
    k = float(k)
    return {'EXACTLY': n == k, 'AT-LEAST': n >= k, 'AT-MOST': n <= k, 'MORE-THAN': n > k, 'FEWER-THAN': n < k}[name]


def substitute(f, var, value):
    if isinstance(f, T.Atom):
        return T.Atom(f.pred, [T.Term(value) if (a is not None and a.r() == var) else a for a in f.args])
    if isinstance(f, T.Not):
        return T.Not(substitute(f.phi, var, value))
    if isinstance(f, T.Tense):
        return T.Tense(f.op, substitute(f.phi, var, value))
    if isinstance(f, T.And):
        return T.And([substitute(p, var, value) for p in f.parts])
    return f


def prob(model, holder, phi, cond=None):
    m = model['measures'][holder]
    num = den = 0.0
    for w, weight in m.items():
        if cond is None or truth(model, w, cond):
            den += weight
            if truth(model, w, phi):
                num += weight
    if den == 0:
        raise Undecided(f'{holder} gives the condition probability 0')
    return num / den


def db(p):
    if p <= 0:
        return -math.inf
    if p >= 1:
        return math.inf
    return 10 * math.log10(p / (1 - p))


def weight(model, holder, e, h, rival=None, bg=None):
    rival = rival or T.Not(h)
    a = prob(model, holder, e, T.And([h, bg]) if bg else h)
    b = prob(model, holder, e, T.And([rival, bg]) if bg else rival)
    if a == 0 and b == 0:
        raise Undecided('the evidence has probability 0 either way')
    if b == 0:
        return math.inf
    if a == 0:
        return -math.inf
    return 10 * math.log10(a / b)


def value_of(model, c):
    h = T.holder_str(c.holder, c.time)
    a = c.args
    if c.kind == 'P':
        return prob(model, h, a['phi'], a.get('cond'))
    if c.kind == 'dB':
        return db(prob(model, h, a['phi'], a.get('cond')))
    if c.kind == 'W':
        return weight(model, h, a['e'], a['h'], a.get('rival'), a.get('bg'))
    if c.kind == 'OV':
        w = lambda e: weight(model, h, e, a['h'], a.get('rival'))
        return w(a['e1']) + w(a['e2']) - w(T.And([a['e1'], a['e2']]))
    raise ValueError(c.kind)


def compare(x, op, v, kind):
    if v == '?':
        raise Undecided('a question')
    if op == '=':
        if math.isinf(v):
            return x == v
        tol = 0.005 if kind == 'P' else (0.5 if float(v).is_integer() else 0.05)
        return abs(x - v) < tol  # a whole number of decibans is a rounded value
    if op == '≈':
        tol = 0.05 if kind == 'P' else max(1.0, 0.2 * abs(v))
        return abs(x - v) <= tol
    return {'≥': x >= v - EPS, '≤': x <= v + EPS, '>': x > v + EPS, '<': x < v - EPS}[op]


def claim_truth(model, c):
    if isinstance(c, T.Band):
        x = db(prob(model, c.holder.r(), c.phi))
        return (c.lo is None or x > c.lo) and (c.hi is None or x < c.hi)
    return compare(value_of(model, c), c.op, c.value, c.kind)


def check(model, clause):
    if clause.kind in ('EVID', 'ASK'):
        return None
    try:
        return truth(model, model['actual'], clause.formula)
    except Undecided:
        return None


def check_text(model, text):
    """Translate text and check every clause; returns [(line, True/False/None)]."""
    return [(c.r(), check(model, c)) for c in T.clauses(T.parse_trees([text])[0])]


if __name__ == '__main__':
    import json
    if len(sys.argv) != 3:
        print('usage: python3 semantics/model.py MODEL.json "SENTENCE"')
        sys.exit(2)
    with open(sys.argv[1], encoding='utf8') as f:
        mdl = json.load(f)
    for line, ok in check_text(mdl, sys.argv[2]):
        print({True: 'true ', False: 'FALSE', None: '  -  '}[ok], line)
