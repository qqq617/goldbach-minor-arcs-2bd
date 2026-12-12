"""Integer and rational model for the square-root transfer in note 271."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, lcm

from check_254 import mobius, prime_factors
from check_256 import divisors, rough
from check_258 import prefix


def check_parity():
    pairs = even = large = triples = 0
    for v in range(2, 70001):
        if not mobius(v):
            continue
        p = prime_factors(v)
        M = prefix(v, isqrt(v))
        if len(p) == 1:
            assert M == 1
        elif len(p) % 2 == 0:
            assert M == 0
            even += 1
            pairs += len(p) == 2
        if len(p) > 1 and p[-1]**2 > v:
            assert M == 0
            large += 1
        if len(p) == 3 and p[-1]**2 < v:
            assert M == -2
            triples += 1
    assert pairs and triples and even > pairs
    return pairs, even, large, triples


def check_true_rows():
    # Full inclusion-exclusion, before the asymptotic truncation. Keep the sign
    # of mu(e), repeated d0/sigma factors and non-unit d against A.
    total = nonunits = squares = common = 0
    left, right = Counter(), Counter()
    for A, a, b, e in product(range(1200, 4400, 74), (7, 11), (13, 17, 19), range(2, 18)):
        w = b*e
        if not mobius(e) or gcd(A, a*w) > 1:
            continue
        for v in range(1, A//a+1):
            rem = A-a*v
            if rem > 0 and rem % w == 0 and rough(v, 5):
                left[A, a, b, e, v] = prefix(v, isqrt(v))*mobius(e)
        for d0, sigma in product(range(1, isqrt(A//a)+1), divisors(30)):
            d = lcm(d0, sigma)
            if gcd(w, a*d) != 1 or not mobius(d0):
                continue
            t0 = A*pow(w, -1, a*d) % (a*d)
            for t in range(t0 or a*d, (A-a*d0*d0)//w+1, a*d):
                v, r = divmod(A-w*t, a)
                assert not r and v % d == 0 and d0*d0 <= v
                right[A, a, b, e, v] += mobius(e)*mobius(d0)*mobius(sigma)
                total += 1
                nonunits += gcd(d, A) > 1
                squares += v == d0*d0
                common += gcd(b, e) > 1
    assert all(left[key] == right[key] for key in set(left) | set(right))
    assert nonunits and squares and common and any(right.values())
    return total, nonunits, squares, common


def check_inverses():
    primes, H = (11, 13, 17, 19, 23), 5
    hs = [h for h in range(-H, H+1) if h]
    A = 210
    labels = repeated = equal = lifted = 0
    for d, w in product((2, 5, 11, 33, 55, 77), (4, 5, 9, 11, 17, 22, 37)):
        table = Counter()
        for a, b in product(primes, repeat=2):
            if gcd(w, a*b*d) != 1:
                continue
            ia, ib = pow(w, -1, a*d), pow(w, -1, b*d)
            s = a*b if a != b else a
            I = pow(w, -1, s*d)
            aux = next(r for r in (2, 3, 5, 7) if gcd(r, s*d) == 1)
            Ir = pow(aux*w, -1, s*d)
            for h, k in product(hs, repeat=2):
                y = h*b-k*a if a != b else h-k
                if a != b:
                    assert y
                    table[s, y] += 1
                    repeated += d % a == 0 or d % b == 0
                else:
                    equal += 1
                lhs = Q(A*h*ia, a*d) - Q(A*k*ib, b*d)
                rhs = Q(A*y*I, s*d)
                assert (lhs-rhs).denominator == 1
                assert (rhs-Q(A*aux*y*Ir, s*d)).denominator == 1
                labels += 1
                lifted += 1
        assert max(table.values(), default=0) <= 2
    assert repeated and equal
    return labels, repeated, equal, lifted


def check_special_divisors():
    N, H = 30, 8
    primes = [a for a in range(N+1, 2*N+1) if prime_factors(a) == (a,)]
    hs = [h for h in range(-H, H+1) if h]
    checks = hits = 0
    for lam in (1, 2, 3, 4, 6, 7, 8, 12, 16, 24, 25, 32, 36, 48, 64, 75, 125, 256):
        for h, k, a in product(hs, hs, primes):
            vals = [b for b in primes if b != a and (h*b-k*a) % lam == 0]
            g = gcd(lam, h)
            if vals:
                assert gcd(lam, k) == g
                assert len(set(b % (lam//g) for b in vals)) == 1
                assert len(vals) <= 1+N*g//lam
                hits += len(vals)
            checks += 1
    return checks, hits


def check_exponents():
    theta = Q(7, 32)
    peaks = [-10]*3
    corners = 0
    for n, d, w in product((199, 201), (250, 401), (538, 542)):
        n, d, w = (Q(t, 1000) for t in (n, d, w))
        h = Q(1, 2000)+n+d+w-1
        assert h <= Q(289, 2000) and (1+theta)*h < n
        base = theta+2*n+2*h-2*(d+w+2*n)
        for i, bracket in enumerate((d+w+4*n, 1+h+3*n, 2*w+h+n)):
            peaks[i] = max(peaks[i], base+bracket)
        corners += 1
    assert peaks[:2] == [-Q(133, 4000), -Q(131, 4000)]
    assert peaks[2] <= -Q(169, 4000)
    return corners, *(str(t) for t in peaks)


if __name__ == "__main__":
    print("Pairs, even parity, large primes, balanced triples:", *check_parity())
    print("Congruences, nonunit d, square boundaries, shared b/e:", *check_true_rows())
    print("Phases, repeated primes, equal primes, auxiliary lifts:", *check_inverses())
    print("Special-divisor tests, hits:", *check_special_divisors())
    print("Affine corners and maxima:", *check_exponents())
