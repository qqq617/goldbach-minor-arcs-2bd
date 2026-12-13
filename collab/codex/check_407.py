"""Exact finite checks for the prescribed class and determinant in 407."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd

from check_296 import run_lean


def groups(stats):
    primes = (5, 7, 11, 13, 17, 19, 23, 29, 31)
    A = 2*37
    for a, g, u, v, c0, d0 in product((3, 5), (1, 2, 3), (1, 5), (1, 7),
                                      range(3, 22), range(1, 8)):
        c, d, r = c0*v, d0*u, a*g
        if gcd(a, A*c*d) > 1 or gcd(c, d) > 1 or gcd(u*v, A) > 1:
            continue
        B = A*r
        slots = {}
        hits, X = {}, {}
        for s in primes:
            if gcd(s, A*c) != 1 or (d0*s-c0) % a:
                continue
            # A toy nonnegative weight also includes negative Y and Y = 0.
            hits[s] = [(Y, F(1+abs(Y+2), 7)) for Y in range(-c, c+1)
                       if (d*s*Y-B) % c == 0]
            X[s] = sum(x for _, x in hits[s])
            slots.setdefault(s % r, []).append(s)
            z, rem = divmod(d0-c*pow(s*v, -1, a), a)
            assert rem == 0 and gcd(z*u*s, c) == 1
            assert (B*pow(d*s, -1, c)-A*g*pow(z*u*s, -1, c)) % c == 0
            stats["reduced phases"] += 1
        for group in slots.values():
            n = len(group)
            main = n*(n-1)
            z = sum(X[s]-1 for s in group)
            diag = sum((X[s]-1)**2 for s in group)
            pair = F(0)
            split = Counter()
            for s, t in permutations(group, 2):
                for (Y, w1), (Z, w2) in product(hits[s], hits[t]):
                    k, rem = divmod(s*Y-t*Z, c)
                    assert rem == 0
                    L1, L2 = (d*s*Y-B)//c, (d*t*Z-B)//c
                    assert L1-L2 == k*d
                    assert s*Y*L2-t*Z*L1 == -B*k
                    assert (u*Y-v*L1) % a == (u*Z-v*L2) % a == 0
                    if B % c:
                        assert s*Y-k*c != 0 and Y*Z != 0
                    if k:
                        D, C = (L1-L2)//k, (s*Y-t*Z)//k
                        assert D*s*Y-C*L1 == D*t*Z-C*L2 == B
                        stats["determinants with nonzero k"] += 1
                        if k % a == 0:
                            stats["nonzero k divisible by a"] += 1
                    else:
                        stats["zero differences"] += 1
                    pair += w1*w2
                    case = "exception" if B % c == 0 else "small" if abs(k) <= 3 else "large"
                    split[case] += w1*w2
                    stats[case] += 1
            assert z*z == diag+pair-main-2*(n-1)*z
            assert pair == sum(split.values())
            stats["prescribed groups"] += 1


def costs(stats):
    for x, y, z, p, e in product((229990, 230010), (229990, 230010),
                                 (229990, 230010), (499990, 500000), (62490, 62500)):
        w, q, a = 1000000-x-y-z, p+e, 39500
        f = x+w-p
        h = 2*q+f-1000000
        mixed = (2*f+e+F(h, 2)-w-F(3*a, 2)+F(7, 64)*(f-a)
                 +F(500000-x-2*e, 2)+F(f+h-e, 2))
        assert mixed <= F(-11905, 32)
        assert 2*f+h-2*a-w-e-x < -430000
        assert 2*f+2*h-(q+f) < -180000
        assert 24000+2*f+h-a-x <= -420
        assert 2*f-a-x < -180000
        assert 1000000+f-(q+f) == q+f-h == 1000000-q
        stats["box endpoints"] += 1


def finite():
    stats = Counter()
    groups(stats)
    costs(stats)
    print(dict(stats), flush=True)
    assert len(stats) == 9 and min(stats.values()) > 0


if __name__ == "__main__":
    finite()
    run_lean(407, "QuotientTransfer", "RightProduct", "SplitCriteria",
             "BalancedCore", "BalancedProjection", "SelectedPairs")
