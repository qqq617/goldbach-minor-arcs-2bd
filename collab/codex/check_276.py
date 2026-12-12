"""Checks of the seven composite-divisor windows in note 276."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd

from check_254 import mobius
from check_256 import divisors


def intervals():
    boxes = (
        (3330, 3612, 2100, 2450),
        (3920, 4222, 1510, 1540),
        (3250, 3290, 2180, 2540),
        (3840, 4005, 1590, 1980),
        (3270, 3780, 2180, 2310),
        (3170, 3840, 2260, 2310),
        (3330, 3840, 2100, 2310),
    )
    count = 0
    mins = [Q(2)]*3
    for a, b, l, u in boxes:
        for x, y in product((a, b), (l, u)):
            x, y = Q(x, 10000), Q(y, 10000)
            loss = Q(7, 64)+x+Q(542, 1000)+4*y+max(0, Q(1, 4)-y)
            mins = list(map(min, mins, [x+y-Q(542, 1000), 1-2*x-y, 2-loss]))
            assert Q(7, 32)*(2*x+3*y-1)-(x+y-Q(462, 1000)) < -Q(4, 1000)
            count += 1
    assert mins == [Q(1, 1000), Q(1, 1000), Q(97, 40000)]
    return count, *(str(m) for m in mins)


def induced_terms():
    # Primitive quadratic characters lifted to multiples of their conductor.
    labels = nonunits = 0
    short = [p*q for p in (11, 13, 17) for q in (19, 23, 29, 31)]
    for h in (3, 5, 7, 11, 13):
        def chi(m):
            if m % h == 0:
                return 0
            return 1 if pow(m, (h-1)//2, h) == 1 else -1
        for q in range(h, 500, h):
            direct = sum(chi(n) for n in short if gcd(n, q) == 1)
            full = sum(mobius(t)*chi(t)*sum(chi(n//t) for n in short if n % t == 0)
                       for t in divisors(q))
            assert direct == full
            labels += 1
            nonunits += any(gcd(n, q) > 1 and chi(n) for n in short)
    return labels, nonunits


def frequency_lines():
    # Non-coprime s,t: both the diagonal and the multiplicity use gcd(s,t).
    hits = zeros = total = 0
    S, H = 21, 8
    hs = [h for h in range(-H, H+1) if h]
    for s, t in product(range(S, 2*S), repeat=2):
        g = gcd(s, t)
        lines = Counter(i*t-j*s for i in hs for j in hs)
        assert lines[0] == 2*(H//(max(s, t)//g))
        assert max(lines.values()) <= 1+2*H*g//S
        total += sum(lines.values())
        zeros += lines[0]
        hits += g > 1 and s != t and lines[0] > 0
    assert hits and zeros
    return total, zeros, hits


def blocked_groupings():
    tested = 0
    for subset in product((0, 1), repeat=4):
        if not any(subset):
            continue
        n = sum(t*w for t, w in zip(subset, (200, 200, 205, 395)))
        for r, s in product((0, 60), (230, 250)):
            assert n+r+s <= 515 or 2*(n+r)+s >= 1020
            tested += 1
    return tested


def count_deletions():
    tags = 0
    for t, q in product((11, 13, 17, 19), range(2, 64)):
        if gcd(t, q) != 1:
            continue
        N = 1200
        hist = Counter(n % q for n in range(N, 2*N) if n % t == 0 and gcd(n, q) == 1)
        assert sum(k*k for k in hist.values()) <= (1+N//t)*(1+N//(q*t))
        tags += 1
    return tags


if __name__ == "__main__":
    print("Corners and minimum margins:", *intervals())
    print("Induced terms with and without omissions:", *induced_terms())
    print("Frequency pairs, zeros, different shared factors with zeros:", *frequency_lines())
    print("Unit class deletion cases:", count_deletions())
    print("Blocked elementary groupings:", blocked_groupings())
