"""Finite checks for 409. All period means and changes of variable are exact."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm

from check_296 import run_lean


@lru_cache(maxsize=None)
def units(l):
    return tuple(t for t in range(l) if gcd(t, l) == 1)


def phi(l):
    return len(units(l))


def periods(stats):
    for A, l in product((6, 10, 18, 44, 70), range(1, 18)):
        h = gcd(A, l)
        z = phi(l)//phi(l//h)
        classes = [tuple(t for t in units(l) if (t*m-A) % l == 0) for m in range(l)]
        for m, choices in enumerate(classes):
            assert len(choices) == z*int(gcd(m, l) == h)
            stats["fibres"] += 1
        for p, q in product((2, 3, 5, 7), repeat=2):
            if gcd(A, p*q) > 1:
                continue
            L, j = l*lcm(p, q), l*gcd(p, q)
            assert z*phi(L//h) == phi(L)
            assert phi(l*p)*phi(l*q) == phi(L)*phi(j)
            for U, V in ((1, 1), (1, 1+l), (1, 1+2*l), (1, 1+l*p), (11, 13), (13, 17)):
                if gcd(U, l*p*A) != 1 or gcd(V, l*q*A) != 1:
                    continue
                raw, tx, ty, cc, naive = 0, 0, 0, 0, 0
                for m in range(L):
                    x, y = (m*U-A) % (l*p) == 0, (m*V-A) % (l*q) == 0
                    naive += x*y
                    for b in classes[m % l]:
                        a1, a2 = x and U % l == b, y and V % l == b
                        raw += a1*a2
                        tx += a1*(m % q != 0)
                        ty += a2*(m % p != 0)
                        cc += (m % p != 0)*(m % q != 0)
                        if h == 1:
                            assert a1 == x and a2 == y
                assert raw == int((U-V) % j == 0)
                assert F(tx, phi(l*q)) == F(ty, phi(l*p)) == F(1, phi(j))
                assert F(cc, phi(l*p)*phi(l*q)) == F(1, phi(j))
                stats["four full period totals"] += 1
                if naive != raw:
                    assert h > 1
                    stats["wrong if labels erased"] += 1
                if h > 1:
                    stats["nonunit moduli"] += 1
                    if l % p == 0:
                        stats["nonunit with p dividing l"] += 1


def positive_hits(stats):
    for c0, d0, s, l, u, v in product((77, 91, 119, 143), (5, 7, 11, 13),
                                        (5, 7, 11), range(1, 13), (2, 3, 5), (3, 5, 7)):
        ds, c = d0*s, c0*v
        if c0 <= ds or (c0-ds) % l or gcd(ds*u, c) != 1 or u == v:
            continue
        r = (c0-ds)//l
        # Construct at least one prescribed positive hit, then enumerate the entire interval.
        b = next(y for y in range(1, v+1) if ((3+2*l*u*v)*r+u*y) % v == 0)
        A = (3+2*l*u*v)*c0+l*u*b
        mmax = (A-1)//c0
        original = {(m, (A-c0*m)//(l*u), (A-ds*m)//(l*v))
                    for m in range(1, mmax+1) if (A-c0*m) % (l*u) == (A-ds*m) % (l*v) == 0}
        switched = set()
        for y in range(1, (A-1)//(l*u)+1):
            if (ds*u*y+A*r) % c:
                continue
            m, rem = divmod(A-l*u*y, c0)
            assert rem == 0
            Ls = (ds*u*y+A*r)//c
            assert min(m, y, Ls) > 0
            switched.add((m, y, Ls))
        assert original == switched and len(original) >= 3
        # Volume identity for arbitrary rational integral of the original smooth weight.
        integral, X = F(17, 23), F(31, 4)
        assert integral/(l*u*v) == X/c*(integral*c0/(l*u*X))
        stats["positive changes of variable"] += 1
        stats["positive hits"] += len(switched)


def finite():
    stats = Counter()
    periods(stats)
    positive_hits(stats)
    print(dict(stats), flush=True)
    assert len(stats) == 7 and min(stats.values()) > 0


if __name__ == "__main__":
    finite()
    run_lean(409, "CommonResidueLift")
