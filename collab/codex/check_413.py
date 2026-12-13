"""Exact block variances, primitive induction and quotient checks in 413."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd

from check_296 import run_lean


def mu(n):
    p = 2
    ans = 1
    while p*p <= n:
        if n % p == 0:
            n //= p
            ans *= -1
            if n % p == 0:
                return 0
        p += 1
    return ans if n == 1 else -ans


def legendre(x, p):
    a = pow(x, (p-1)//2, p)
    return -1 if a == p-1 else a


def finite():
    # Here B = 24, Omega = 3 and all prime factors of U exceed 3.
    P = 72
    pairs = [(s, w) for s in (13, 17, 19, 23, 29, 31) for w in range(13, 90)
             if gcd(w, 6) == 1]
    blocks = defaultdict(list)
    for s, w in pairs:
        blocks[(s*w-1)//P].append(s*w)
    var = twists = induced = diffs = shared = 0
    for block in blocks.values():
        assert max(block)-min(block) < P
        for l in range(24, 48):
            units = [a for a in range(l) if gcd(a, l) == 1]
            counts = [sum(u % l == a for u in block) for a in units]
            mean = Q(sum(counts), len(counts))
            square = sum((x-mean)**2 for x in counts)
            ok = [x for x in block if gcd(x, l) == 1]
            assert square == sum((x-y) % l == 0 for x, y in product(ok, repeat=2)) - (
                Q(len(ok)**2, len(units)))
            var += 1
            for b in (3, 5, 7, 11):
                if l % b:
                    continue
                lhs = sum(legendre(x, b) for x in ok)
                rhs = 0
                for a in range(1, l+1):
                    if l % a == 0 and gcd(a, b) == 1:
                        part = mu(a)*sum(legendre(u, b) for u in block if u % a == 0)
                        if a > 1 and part:
                            induced += 1
                            assert gcd(a, 6) == 1
                        rhs += part
                assert lhs == rhs
                twists += 1
            for a, b in product(ok, repeat=2):
                if a <= b or (a-b) % l:
                    continue
                r = (a-b)//l
                assert 1 <= r <= 3 and gcd(a, b) == 1 and gcd(a*b, r) == 1
                diffs += 1
                for p in (5, 7, 11):
                    if (a-b) % (p*l) == 0:
                        shared += 1
    assert induced and diffs and not shared
    print("blocks:", len(blocks), "variances:", var, "induced characters:", twists,
          "nontrivial correction terms:", induced, "nonzero quotients:", diffs)
    intervals = 0
    for c0, d0, r in product(range(800, 1201, 7), range(14, 27), (1, 2, 3)):
        if gcd(d0, r) > 1:
            continue
        hits = [s for s in range(1, 90) if (c0-d0*s) % r == 0
                and 24 <= (c0-d0*s)//r < 48 and (c0-1)//P == (d0*s-1)//P]
        if hits:
            assert all(s % r == c0*pow(d0, -1, r) % r for s in hits)
            assert d0*(hits[-1]-hits[0]) <= r*24
            assert d0*(len(hits)-1) <= 24
            intervals += 1
    print("local intervals:", intervals)
    costs = []
    for x, y, z, p, e, g in product((22999, 23001), (22999, 23001), (22999, 23001),
                                    (49999, 50000), (6249, 6250), (0, 600)):
        if not x <= y <= z:
            continue
        w = 100000-x-y-z
        f = x+w-p-g
        h = 2*(p+e)+f-100000
        assert 3397 <= f and 26990 < p+g-x and e-g > 5648
        assert f-y-z < -41000 and -3710 < f+h-x <= -2493 and 2*f+h-x < 1510
        assert (100000-p-e)+w+e-g+x-f == 100000
        costs.append(f+Q(3, 2)*(p+e+f)-100000)
    assert max(costs) < -5600
    print("vertices:", len(costs), "maximum mixed cost:", float(max(costs)/100000))


if __name__ == "__main__":
    finite()
    run_lean(413, "LocalProductBlocks")
