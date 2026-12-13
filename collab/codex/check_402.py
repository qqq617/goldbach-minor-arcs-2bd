"""Exact finite checks for 402. No use of a spectral estimate."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm
from random import Random

from check_296 import run_lean


def test_signs(stats):
    rng = Random(402)
    tests = [[500000], [167250, 332750], [167251, 332749],
             [190400, 309600], [190401, 309599],
             [90000, 90000, 320000], [185000, 185000, 130000]]
    for _ in range(18000):
        p = rng.randint(499990, 500000)
        cuts = [0]+sorted(rng.sample(range(1, p), rng.randint(1, 9)))+[p]
        tests.append([y-x for x, y in zip(cuts, cuts[1:])])
    for terms in tests:
        # Distinct formal prime labels can have the same scale.
        sub = [(sum(c), (-1)**n) for n in range(len(terms)+1)
               for c in combinations(terms, n)]
        top = sum(v for s, v in sub if s <= 190400)
        bottom = sum(v for s, v in sub if s <= 167250)
        delta = sum(v for s, v in sub if 167250 < s <= 190400)
        assert top-bottom == delta
        stats["two cutoffs"] += 1
        total = sum(terms)
        if len(terms) == 1:
            assert top == bottom == 1
        elif total-max(terms) <= 190400:
            assert top == 0
            stats["zero at upper cutoff"] += 1
        else:
            assert any(118900 <= s <= 167250 or 190400 <= s <= total-190400
                       for s, _ in sub)
            stats["composite split"] += 1
        if not any(118900 <= s <= 167250 or 190400 <= s <= total-190400
                   for s, _ in sub):
            assert int(len(terms) == 1)-bottom == delta
            stats["positive difference"] += delta > 0
            stats["negative difference"] += delta < 0


def test_crt(stats):
    # Threshold 5. None of b1, b2 is prime. Some have repeated factors.
    rough = [49, 77, 91, 119, 121, 143, 169, 187, 209, 221, 247]
    large = [7, 11, 13, 17, 19, 23]
    for b1, b2, p1, p2 in product(rough, rough, large, large):
        if p1 == p2:
            continue
        for l, j01, j02 in [(2, 1, 1), (3, 1, 1), (1, 4, 8), (1, 12, 6),
                            (1, 15, 20), (1, 7, 2), (1, 14, 3), (1, 9, 5)]:
            k1, k2 = b1*j01, b2*j02
            g = gcd(k1, k2)
            if g > 5:
                continue
            assert j01 % g == j02 % g == 0
            d = l*g
            R, S = p2*(j01//g), p1*(j02//g)
            left = gcd(p1, k1*l) == gcd(p2, k2*l) == 1
            right = gcd(p1*p2, d) == gcd(R*b1, S*b2) == 1
            assert left == right
            stats["unit tests"] += 1
            if not right or (p1-p2) % d:
                continue
            f = (p1-p2)//d
            inv = pow(R*b1, -1, S*b2)
            modulus = lcm(l*k1, l*k2)
            A = 2**7*29+3
            if gcd(A, modulus*p1*p2) > 1:
                continue
            t, rem = divmod(A*(1+d*f*(k1//g)*inv), p1)
            assert rem == 0
            assert (p1*t-A) % (l*k1) == (p2*t-A) % (l*k2) == 0
            ph = Fraction(A, p1*modulus)+Fraction(A*f*inv, S*b2)
            assert (ph-Fraction(t, modulus)).denominator == 1
            stats["CRT phases"] += 1
            stats["cross factors"] += b1 % p2 == 0 or b2 % p1 == 0
            stats["delta > 1"] += g > 1


def test_center(stats):
    for C, M, T in product(range(2, 65), range(1, 41), (10, 23, 51)):
        A = 2*3*5*7
        if gcd(A, C) > 1 or gcd(M, C) > 1:
            continue
        sol = A*pow(M, -1, C) % C
        phi = sum(gcd(j, C) == 1 for j in range(C))
        # Fourier transform on the cyclic group in the integral variable.
        errs = []
        for t in range(T):
            counts = [int((M*j-A) % C == 0)*phi-int(gcd(j, C) == 1)
                      for j in range(t, t+C)]
            assert sum(counts) == 0
            errs.append(counts[0])
        assert sum(errs) == sum(int((t-sol) % C == 0)*phi-int(gcd(t, C) == 1)
                                for t in range(T))
        stats["centers"] += 1


def finite():
    stats = Counter()
    test_signs(stats)
    test_crt(stats)
    test_center(stats)
    assert min(stats.values()) > 0
    print(dict(stats), flush=True)


if __name__ == "__main__":
    finite()
    run_lean(402, "QuotientTransfer", "RightProduct", "SplitCriteria",
             "BalancedCore", "FiveMiddle", "BalancedIntegers")
