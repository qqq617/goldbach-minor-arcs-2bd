"""Checks of the exact combinatorics and exponent budget in note 272."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import gcd, isqrt, prod

from check_254 import mobius, prime_factors
from check_256 import divisors
from check_258 import prefix


def check_marks():
    # Integer proxies for both separate prime bands and the pair cutoff.
    counts = Counter()
    for k in range(3, 9):
        for factors in combinations((2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37), k):
            v = prod(factors)
            classes = [[p for p in factors if p <= 3], [p for p in factors if 17 <= p <= 23]]
            if classes[0]:
                index, tags = 1, classes[0]
            elif classes[1]:
                index, tags = 2, classes[1]
            elif factors[0]*factors[1] <= 77:
                index = 3
                tags = [p*q for p, q in combinations(factors, 2) if p*q <= 77
                        and all(q < r for r in factors if r not in (p, q))]
                assert len(tags) == 1
            else:
                counts[4] += 1
                continue
            counts[index] += 1
            val = Q(0)
            for u in tags:
                v1 = v//u
                denominator = (1+sum(p in tags for p in prime_factors(v1))) if index < 3 else 1
                val += Q(sum(mobius(d)*mobius(e)
                             for d in divisors(u) for e in divisors(v1)
                             if (d*e)**2 <= v), denominator)
            assert val == prefix(v, isqrt(v))
    assert all(counts[i] for i in range(1, 5))
    return tuple(counts[i] for i in range(1, 5))


def check_common_and_recovery():
    short = [p*q for p, q in combinations((7, 11, 13, 17, 19, 23), 2)]
    hits = shared = recovered = 0
    for l in (1, 2, 3, 5, 6, 10, 15):
        for u, v in product(short, repeat=2):
            if u == v or (u-v) % l:
                continue
            hits += 1
            g = gcd(u, v)
            if g != 1:
                assert g in prime_factors(u) and ((u//g)-(v//g)) % l == 0
                shared += 1
            else:
                for h in (-3, -2, -1, 1, 2, 3):
                    t = ((u-v)//l)*h
                    assert t and (u-v)*h//t == l
                    recovered += 1
    assert shared and recovered
    return hits, shared, recovered


def check_phases():
    # The two sides use disjoint prime sets, with possible repetitions
    # among R1 and R2 or among S1 and S2.
    red = (7*11, 7*13, 11*13)
    blue = (17*19, 17*23, 19*23)
    tags = []
    for r, s, l, h in product(red, blue, (1, 2, 3, 5), (-2, -1, 1, 2)):
        if (s-r) % l == 0:
            tags.append((r, s, ((s-r)//l)*h))
    zero = nonzero = repeated = 0
    b, c, A = 29, 31, 120
    def phase(tag):
        r, s, t = tag
        return Q(A*t*pow(r*b, -1, s*c), s*c)
    for tag1, tag2 in product(tags, repeat=2):
        r, s, t = tag1
        R, S, T = tag2
        y = t*R*S-T*r*s
        combined = Q(A*y*pow(r*R*b, -1, s*S*c), s*S*c)
        assert (phase(tag1)-phase(tag2)-combined).denominator == 1
        zero += y == 0
        nonzero += y != 0
        repeated += gcd(r, R) > 1 or gcd(s, S) > 1
    return zero, nonzero, repeated


def check_counts():
    # Compare the determinant count with a separate product enumeration.
    Z, Y = 28, 6
    pairs = [(x, y) for x in range(Z, 2*Z) for y in range(-Y, Y+1) if y]
    products = Counter(x*y for x, y in pairs)
    direct = Counter()
    for (x, t), (y, u) in product(pairs, repeat=2):
        direct[t*y-u*x] += 1
    assert direct[0] == sum(v*v for v in products.values())
    totals = Counter()
    for (x, i), (y, j) in product(products.items(), repeat=2):
        totals[x-y] += i*j
    assert direct == totals
    for lam in (1, 2, 3, 4, 7, 11, 24, 68):
        classes = Counter()
        for value, count in products.items():
            classes[value % lam] += count
        assert sum(count for k, count in direct.items() if k % lam == 0) == sum(
            c*c for c in classes.values())
    return sum(direct.values()), direct[0]


def check_sparse_labels():
    total = dense = 0
    H = 4
    for a, b in combinations((41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89), 2):
        actual = set()
        for l in divisors(b-a):
            for h in range(1, H+1):
                actual.add(((b-a)//l)*h)
        assert len(actual) <= H*len(divisors(b-a))
        total += len(actual)
        dense += H*(b-a)
    assert total < dense
    # Fix the denominator factors, then count the h2 progression in (6).
    checked = 0
    for lam, f1, f2, h1 in product((1, 2, 3, 4, 5, 8, 12, 24, 36, 48),
                                    range(1, 8), range(1, 8), range(1, H+1)):
        x1, x2 = 7*11, 13*17
        vals = [h2 for h2 in range(1, H+1) if (f1*h1*x2-f2*h2*x1) % lam == 0]
        step = lam//gcd(lam, f2)
        assert len(set(h % step for h in vals)) <= 1 and len(vals) <= 1+H//step
        checked += 1
    for n, lam in product((6, 12, 32), range(1, 101)):
        assert sum(gcd(lam, u-v) for u in range(n) for v in range(n)
                   if u != v) <= 2*n*n*len(divisors(lam))
    return total, dense, checked


def check_ranges():
    cases = 0
    for n, e, b in product((0, 550, 612, 1100, 1160), (590, 610), (4790, 4810)):
        P, j = (0, e) if n < 612 else (e, 0)
        H = P+2*b+2*j+n-10000
        Y = n-P+H
        T = n+j
        assert T <= 1160 and H >= T+170
        assert Y-2*T == 2*b-10000 <= -380
        assert -2+Q(7, 32)+Q(2*b+6*T+2*e, 10000) <= -Q(1, 800)
        cases += 1
    for x, y in combinations_with_replacement(range(551, 612), 2):
        if x+y <= 1160:
            assert 1100 < x+y and y < 610
    assert 550+7*1160 > 8010 and 13*612 < 7990 and 7*1160 > 8010
    return cases


if __name__ == "__main__":
    print("Mark counts, three classes and remainder:", *check_marks())
    print("Congruences, shared primes, recovered moduli:", *check_common_and_recovery())
    print("Zero phases, nonzero phases, same-color repeats:", *check_phases())
    print("Determinants, diagonal:", *check_counts())
    print("Sparse labels, full intervals, special-divisor progressions:", *check_sparse_labels())
    print("Range corners:", check_ranges())
