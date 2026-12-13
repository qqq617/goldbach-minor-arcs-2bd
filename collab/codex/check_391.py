"""Integer sieve, split choices and rational bounds for notes 390-391."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

from check_296 import run_lean


def pieces(n):
    factors = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            factors.append(p)
            n //= p
            if n % p == 0:
                return []
        p += 1
    if n > 1:
        factors.append(n)
    return factors


def audit_sieve():
    choices = [0]*4
    cancellation = tested = nonzero = boundary = 0
    for n in range(10, 60001):
        ps = pieces(n)
        if not ps:
            continue
        signed = [(1, 1)]
        for prime in ps:
            signed += [(d*prime, -m) for d, m in signed]
        for cut in [2, 4, 7, 11, 13, 18, 22, 23, 29, 36]:
            if cut**3 >= n:
                continue
            tested += 1
            weight = sum(m for d, m in signed if d <= cut)
            if len(ps) == 1:
                assert weight == 1
                continue
            if ps[-1]*cut >= n:
                assert weight == 0
                boundary += ps[-1]*cut == n
                cancellation += 1
                continue
            nonzero += weight != 0
            if ps[-1]**2 > n:
                d = n//ps[-1]
                mode = 0
            elif ps[-1] >= cut:
                d = ps[-1]
                mode = 1
            else:
                prefix = 1
                for prime in ps:
                    prefix *= prime
                    if prefix >= cut:
                        break
                assert prefix//prime < cut <= prefix < cut**2
                assert prod(ps) == n and n//prefix > cut
                mode = 2 if prefix**2 <= n else 3
                d = min(prefix, n//prefix)
            choices[mode] += 1
            assert n % d == 0 and cut <= d and d*d <= n
    assert min(choices) and boundary and nonzero
    print("Squarefree, cancelled, equality, retained, nonzero",
          tested, cancellation, boundary, choices, nonzero)


def audit_bounds():
    rng = Random(390391)
    # All exponents in millionths. Include intersections and endpoints.
    arows = [0, 0, 0]
    modes = [0, 0, 0, 0]
    new_only = 0
    scale = 10**6
    for b, p, e in list(product([354600, 355000, 365000, 374600],
                                 [466500, 485000, 500000],
                                 [29000, 50000, 62500])) + [
        (rng.randint(354600, 374600), rng.randint(466500, 500000),
         rng.randint(29000, 62500)) for _ in range(16000)
    ]:
        q = p+e
        if q < 529000:
            continue
        assert 92150 <= p-b+250 <= 145650 and 3*(p-b+250) < p
        for t in [0, p-b+300, rng.randint(0, p-b+300)]:
            for a in [139380, min(b//2, t+200), 200000, rng.randint(139380, b//2)]:
                if a < 139380:
                    continue
                if a >= t+e+200:
                    mark, r, row = a, 0, 0
                elif a >= t+200:
                    mark, r, row = a, e, 1
                else:
                    mark, r, row = b-a, 0, 2
                    assert a+b < p+600 and a <= b-a
                arows[row] += 1
                u = mark+r
                f = u-t-e
                h = 2*q+f-scale
                assert f >= 200 and 58200 <= h <= p-t-175000
                assert mark+q <= 797720
                assert (3*u+e+t+max(0, 500000-2*u)
                        +max(0, u+2*p-2*t-scale) <= 995700)
        br = q+150-b
        for d in [p-b+200, br-1, br, (p//2), rng.randint(p-b+200, p//2)]:
            if not p-b+200 <= d <= p//2:
                continue
            for side in (0, 1):
                if (side == 0 and d < br) or (side and d > br):
                    continue
                s = d+side*e
                f, h = b+s-q, b+s+q-scale
                assert f >= 150 and s <= 270550 and b+q <= 937100
                assert 2*b+s <= 999750 and 2*b+q+2*s <= 1852800
                raw = b+q+4*s
                old = raw+F(7*scale, 96)+F(4, 3)*max(0, 250000-s)
                flag = old > 1999800
                modes[side*2+flag] += 1
                if flag:
                    assert 3*f <= s <= 2*h
                    cost = raw+2*max(0, 250000-s)+max(0, F(11*s, 17)-h)
                    assert cost <= 1999300
                    new_only += old >= 2*scale
    assert min(arows+modes) and new_only
    print("Complete rows, split by side and cost, old >= 2", arows, modes, new_only)


if __name__ == "__main__":
    audit_sieve()
    audit_bounds()
    run_lean(391, "QuotientTransfer", "RightProduct")
