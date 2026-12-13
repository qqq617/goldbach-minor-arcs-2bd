"""Exact local checks for the logarithmic fourth moment, notes 370–374."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from random import Random

from check_296 import run_lean


def gram(stats):
    for a, b in product([F(i, 20) for i in range(-26, 27)],
                        [F(0), F(1, 2), F(1, 3), F(1, 7), F(1, 47)]):
        if abs(a) >= 1+b:
            continue
        r = [F(1), a/(1+b)]
        for _ in range(12):
            r.append(a*r[-1] - b*r[-2])
        d = (1, -a, b)
        c = (1-b)*((1+b)**2-a*a)/(1+b)
        assert c > 0
        for m in range(-10, 11):
            term = sum(d[i]*d[j]*r[abs(m-i+j)]
                       for i, j in product(range(3), repeat=2))
            assert term == (c if not m else 0)
            stats['gram'] += 1


def residues(stats):
    rng = Random(372)
    primes = (2, 3, 5, 7, 11, 13, 17)
    for _ in range(48000):
        labels = [rng.randrange(3) for _ in primes]
        v = prod(p for p, i in zip(primes, labels) if i == 1)
        sb = prod(p for p, i in zip(primes, labels) if i == 2)
        d = rng.randrange(1, 251)
        ell = d*d//gcd(d*d, sb)*rng.randrange(1, 61)
        assert (ell*sb) % (d*d) == 0
        c = prod(p*p for p in primes if v % p == 0 and ell % (p*p) == 0)
        u, scale, b1, b2 = [rng.randrange(1, 41) for _ in range(4)]
        H = 1
        for bi in (b1, b2):
            mult = scale*bi*u
            vi = v//gcd(v, mult)
            hi = vi//gcd(d, vi)
            H *= hi
            assert (mult*gcd(d, v)*hi) % v == 0
            r = rng.randrange(1, 41)
            assert v*r//gcd(v*r, mult) % vi == 0
        assert v*v <= H*(scale*u)**2*b1*b2*gcd(d, v)**2
        assert gcd(d, v)**2 <= c
        stats['double'] += 1
        if H > 1 and c > 1:
            stats['both_active'] += 1


def spacings(stats):
    for s, v, R, D in product((4099, 101*109, 103*107, 503*509),
                              (1, 2, 3, 5, 6, 13), (4, 9, 16, 27, 49),
                              (1, 2, 5, 6, 8, 15, 16, 24, 101, 107, 202)):
        if gcd(s, v) != 1 or 4*D*R >= s:
            continue
        rs = [r for r in range(-R, R+1) if gcd(r, s) == 1]
        data = [(r, D*pow(v*r, -1, s) % s, v*abs(r)//gcd(v*r, D))
                for r in rs]
        for i, (r, a, k) in enumerate(data):
            for t, b, h in data[i+1:]:
                j = (a-b+s//2) % s-s//2
                stats["pairs"] += 1
                if 3*abs(j)*v*R*R >= s:
                    continue
                assert j*v*r*t == D*(t-r)
                assert k == h
                assert D*abs(t-r) % (v*r*t) == 0
                stats["close_distinct"] += 1
                stats["opposite"] += int(r*t < 0)
        for k, n in Counter(t[2] for t in data).items():
            assert n <= 2*sum(1 for i in range(1, D+1) if D % i == 0)
            assert k > 0


def ranges(stats):
    for r, v, u in product(range(3000, 3523, 17), range(0, 6201, 20),
                           (F(0), F(4, 17))):
        R, V = F(r, 10000), F(v, 10000)
        H = min(R+V, F(3525, 10000))
        err = F(2, 10000)
        assert max(10*H+2*u-4+2*err, 2*H+2*R-2+err,
                   4*H+u-2+err, 6*H+2*u-2*R-2+err) < 0
        assert 2*H-3*F(4, 17) <= -4*err
        if v:
            assert R-H <= -F(1, 10000)
        stats['switch'] += 1


if __name__ == "__main__":
    counts = Counter()
    for test in (gram, residues, spacings, ranges):
        test(counts)
    assert counts['both_active'] and counts['close_distinct'] and counts['opposite']
    print(dict(counts), flush=True)
    run_lean(374, "TwoRight", "CommonDenominator", "SignedRight",
             "SingleLevelRange", "ThinSix", "EffectiveSix")
