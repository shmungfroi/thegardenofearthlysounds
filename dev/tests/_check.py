"""Small assertion helpers for the Garden's suites (Batch C, 6 Dec 2026).
want(errs, tag, state, key=expected, ...) appends one line to errs for each key whose value is wrong.
An expected value may be a plain value (compared with ==) or one of the matchers below."""

class M:
    def __init__(self, f, desc): self.f, self.desc = f, desc
    def __call__(self, v):
        try: return bool(self.f(v))
        except Exception: return False
    def __repr__(self): return self.desc

def has(s): return M(lambda v: s in v, f'contains {s!r}')
def ends(s): return M(lambda v: v.endswith(s), f'ends with {s!r}')
def starts(s): return M(lambda v: v.startswith(s), f'starts with {s!r}')
def gt(n): return M(lambda v: v > n, f'> {n}')
def ge(n): return M(lambda v: v >= n, f'>= {n}')
def lt(n): return M(lambda v: v < n, f'< {n}')
def ne(x): return M(lambda v: v != x, f'not {x!r}')
def nonempty(): return M(lambda v: bool(v), 'not empty')
def oneof(*xs): return M(lambda v: v in xs, f'one of {xs!r}')

def want(errs, tag, s, **k):
    for key, v in k.items():
        got = s.get(key) if isinstance(s, dict) else s
        ok = v(got) if isinstance(v, M) else got == v
        if not ok: errs.append(f'{tag}: {key} = {got!r}, wanted {v!r}')

def check(errs, tag, cond, detail=''):
    if not cond: errs.append(f'{tag}' + (f': {detail}' if detail else ''))
