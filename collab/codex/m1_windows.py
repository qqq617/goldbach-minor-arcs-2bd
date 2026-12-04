"""Compare the M1 length windows on Claude's residual; sizes are exact grid units."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

SCALE = 16000


def units(value):
    size = round(value * SCALE)
    if abs(size - value * SCALE) > 1e-7:
        raise ValueError(f"Size off the 1/{SCALE} diagnostic grid: {value}")
    return size


@lru_cache(None)
def intervals(right):
    """Open intervals in left exponent, with endpoints in grid units (floats only for display-free comparisons)."""
    ell = sum(right)
    bounds = [[], [], [], []]
    for slots in product(range(4), repeat=len(right)):
        q, zero, one, two = (sum(s for s, k in zip(right, slots) if k == i) for i in range(4))
        diag = one + 2 * two
        spec = q + 8 * zero + 5 * one + 2 * two
        # 32 n < 64 L - 7 L - 32 spec, and 23 n < 32 L -16 spec -7(2 diag-3r).
        r = ell - q
        upper = min((SCALE - diag) / 2, (57 * SCALE - 32 * spec) / 32,
                    (32 * SCALE - 16 * spec - 7 * (2 * diag - 3 * r)) / 23)
        if q < upper:
            bounds[0 if zero == 0 else 1].append((q, upper))
    d = ell - SCALE // 2
    for slots in product(range(3), repeat=len(right)):
        q, u, v = (sum(s for s, k in zip(right, slots) if k == i) for i in range(3))
        if u == 0:
            if 7 * q + 12 * v < 4 * SCALE:
                bounds[2].append((q + 2 * d, SCALE - q))
            if 6 * d < v < SCALE / 10 - 3 * d:
                bounds[3].append((q + 2 * d, SCALE / 2 - 3 * d))
        if u + 6 * d < v < SCALE / 10 - 3 * d - 3 * u / 5:
            bounds[3].append((max(q + 2 * d, u + v + SCALE / 4 + 6.5 * d),
                              SCALE / 2 - 3 * d - u))
    return bounds


@lru_cache(None)
def hit(left, right):
    sums = {0}
    for size in left:
        sums |= {v + size for v in sums}
    return tuple(any(lo + 1e-8 < v < hi - 1e-8 for lo, hi in group for v in sums if v)
                 for group in intervals(right))


def main():
    parser = ArgumentParser(description=__doc__)
    for arg in ('t', 'eta', 'omega'):
        parser.add_argument(arg, type=float)
    args = parser.parse_args()
    scripts = Path(__file__).resolve().parents[1] / 'claude' / 'scripts'
    sys.path.insert(0, str(scripts))
    import y15
    import y26strict
    from y13d import comps
    y26strict.L52 = True
    t, eta, om = args.t, args.eta, args.omega
    ell, step = t + eta, .02
    counts = Counter()
    examples = {}
    for ai in range(round(1/16/step) + 1, round(.25/step) + 1):
        al = ai * step
        for cs, cd in comps(om-al, step):
            for bs, bd in comps(t, step):
                for r0 in y15.RS:
                    if r0 > al:
                        continue
                    shape = (om,ell,eta,al,r0,cs,cd,bs,bd)
                    if y26strict.strict(*shape):
                        continue
                    counts['residual'] += 1
                    if abs(sum(bs)+bd-t) + abs(sum(cs)+cd+al-om) > 1e-8:
                        counts['off-total'] += 1
                        break
                    # Only the smooth variable sizes already present in Claude's test.
                    left = tuple(sorted(units(v) for v in [1-om, al-r0, *cs] if v > 1e-9))
                    right = tuple(sorted(units(v) for v in [eta, bd, *bs] if v > 1e-9))
                    orig, four, m53, m12 = hit(left, right)
                    flags = {'D31-exact': orig, 'four-slot': four, 'M53': m53, 'M51/52': m12}
                    counts.update(k for k, ok in flags.items() if ok)
                    tag = '+'.join(k for k, ok in flags.items() if ok) or 'open'
                    if not any(flags.values()):
                        counts['open'] += 1
                    examples.setdefault(tag, shape)
                    # Match y28resid's first failing r0 per tuple, not an all-r0 certificate.
                    break
    print(dict(counts))
    for tag, shape in examples.items():
        print(tag, shape)


if __name__ == '__main__':
    main()
