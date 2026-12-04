"""Test smooth pivot changes on components that both the old and the M1 windows miss."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

from m1_windows import SCALE, hit, intervals, units


@lru_cache(None)
def anchored(short, other, modulus):
    """A selected subset needs at least one smooth atom of positive length."""
    sums = {0}
    for size in short:
        sums |= {n + size for n in sums}
    sums.discard(0)
    for size in other:
        sums |= {n + size for n in sums}
    for i, windows in enumerate(intervals(modulus)):
        for lo, hi in windows:
            for n in sorted(sums):
                if lo + 1e-8 < n < hi - 1e-8:
                    return ('D31', '039', 'Maynard 5.3', 'Maynard 5.1/2')[i], n


def switched(smooth, other, pivots, extra):
    for i, pivot in enumerate(pivots):
        modulus = tuple(sorted(pivots[:i] + pivots[i+1:] + extra))
        if sum(modulus) > 9 * SCALE // 16:
            continue
        witness = anchored(smooth, other, modulus)
        if witness:
            return (pivot, modulus, *witness)


def type_three(smooth, pivots, extra):
    """Maynard III 5.4, evaluated with exact integer exponents."""
    if len(smooth) < 3:
        return None
    m = SCALE - sum(smooth[-3:])
    for i, pivot in enumerate(pivots):
        mod = pivots[:i] + pivots[i+1:] + extra
        ell = sum(mod)
        delta = ell - SCALE // 2
        rvals = {0}
        for size in mod:
            rvals |= {r + size for r in rvals}
        for r in sorted(rvals):
            q = ell - r
            if m + 4 * delta < r and 2 * m + 4 * delta < q:
                return (pivot, smooth[-3:], m, q, r)


@lru_cache(None)
def retained_difference(smooth, other, mod, auxiliary=False):
    """Test 041 or its auxiliary-modulus variant, with integer exponents."""
    sums = {0}
    for size in smooth:
        sums |= {n + size for n in sums}
    sums.discard(0)
    for size in other:
        sums |= {n + size for n in sums}
    for slots in product(range(4), repeat=len(mod)):
        q, b0, b1, b2 = (sum(v for v, slot in zip(mod, slots) if slot == k) for k in range(4))
        r = b0 + b1 + b2
        u1, u2 = b2, b1 + b2
        lam = u1 + u2
        for n in sorted(sums):
            f = n - q
            if f <= 0 or n + q + lam >= SCALE or 2*r + 3*n >= 2*SCALE:
                continue
            z = max(0, 2*n + lam - SCALE) if auxiliary else f
            base = max(0, 2*n - SCALE) + n + q + 8*r - lam
            if 32*(base + 7*z) + 7*SCALE >= 64*SCALE:
                continue
            if 32*(base + 6*z) + 14*(n - 3*r + u1) + 7*u2 >= 64*SCALE:
                continue
            return n, (q, b0, b1, b2)


def retained_pivot(smooth, other, pivots, extra, auxiliary=False):
    for i, pivot in enumerate(pivots):
        mod = tuple(sorted(pivots[:i] + pivots[i+1:] + extra))
        if sum(mod) <= 9*SCALE//16 and (result := retained_difference(smooth, other, mod, auxiliary)):
            return (pivot, mod, *result)


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ('t', 'eta', 'omega'):
        parser.add_argument(name, type=float)
    args = parser.parse_args()
    scripts = Path(__file__).resolve().parents[1] / 'claude' / 'scripts'
    sys.path.insert(0, str(scripts))
    import y15
    import y26strict
    from y13d import comps
    y26strict.L52 = True
    t, eta, om = args.t, args.eta, args.omega
    ell = t + eta
    def sizes(values):
        return tuple(sorted(units(v) for v in values if v > 1e-9))
    counts, examples = Counter(), {}
    for ai in range(round(1/16/.02) + 1, round(.25/.02) + 1):
        alpha = ai * .02
        for cs, cd in comps(om-alpha, .02):
            for bs, bd in comps(t, .02):
                for r in y15.RS:
                    if r > alpha:
                        continue
                    shape = (om, ell, eta, alpha, r, cs, cd, bs, bd)
                    if y26strict.strict(*shape):
                        continue
                    if abs(sum(bs)+bd-t) + abs(sum(cs)+cd+alpha-om) > 1e-8:
                        counts['off-total'] += 1
                        break
                    left = sizes([1-om, alpha-r, *cs])
                    left_extra = sizes([r, cd])
                    right = sizes([1-ell, *bs])
                    right_extra = sizes([eta, bd])
                    base = sizes([eta, bd, *bs])
                    if any(hit(left, base)):
                        break
                    counts['039-open'] += 1
                    if anchored(left, left_extra, base):
                        tag, witness = 'same pivot, mixed short side', anchored(left, left_extra, base)
                    elif result := switched(left, left_extra, right, right_extra):
                        tag, witness = 'new right pivot', result
                    elif result := switched(right, right_extra, left, left_extra):
                        tag, witness = 'new left pivot', result
                    elif result := type_three(left, right, right_extra):
                        tag, witness = 'Maynard 5.4, right pivot', result
                    elif result := type_three(right, left, left_extra):
                        tag, witness = 'Maynard 5.4, left pivot', result
                    elif result := retained_pivot(left, left_extra, right, right_extra):
                        tag, witness = '041, right pivot', result
                    elif result := retained_pivot(right, right_extra, left, left_extra):
                        tag, witness = '041, left pivot', result
                    elif result := retained_pivot(left, left_extra, right, right_extra, True):
                        tag, witness = '042, right pivot', result
                    elif result := retained_pivot(right, right_extra, left, left_extra, True):
                        tag, witness = '042, left pivot', result
                    else:
                        tag, witness = 'open', None
                    counts[tag] += 1
                    examples.setdefault(tag, (shape, witness))
                    break
    print(dict(counts))
    for tag, example in examples.items():
        print(tag, example)


if __name__ == '__main__':
    main()
