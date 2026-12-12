"""Exact checks for the third and fifth orders and the spectral input."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt, prod

from check_254 import mobius
from check_256 import divisors


def test_counts():
    counts = Counter()
    for k in (3, 5):
        for factors in combinations((11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47), k):
            v = prod(factors)
            if factors[0]**1000 <= v**167 or factors[-1]**2 >= v:
                continue
            # For k=5 every triple above sqrt(v) is required in the model.
            if k == 5 and prod(factors[:3])**2 <= v:
                continue
            short = sum(mobius(d) for d in divisors(v) if d <= isqrt(v))
            assert short == {3: -2, 5: 6}[k]
            counts[k] += 1
    assert counts[3] and counts[5]
    return counts[3], counts[5]


def test_hecke_inversion():
    count = common = 0
    for A, n in product(range(1, 72), repeat=2):
        tags = Counter()
        for d in divisors(gcd(A, n)):
            for e in divisors(gcd(A//d, n//d)):
                tags[A*n//(d*e)**2] += mobius(d)
        assert {k: v for k, v in tags.items() if v} == {A*n: 1}
        count += 1
        common += gcd(A, n) > 1
    return count, common


def test_scaling_matrices():
    def multiply(U, V):
        a, b, c, d = U
        e, f, g, h = V
        return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h
    count = 0
    for r, s in product(range(1, 13), repeat=2):
        if gcd(r, s) != 1:
            continue
        d = pow(r, -1, s)
        k, q = (1-r*d)//s, r*s
        W, inv = (r, -k, q, r*d), (r*d, k, -q, r)
        assert multiply(W, inv) == (r, 0, 0, r)
        for a, b, t, h in product((1, 3), range(-2, 3), (0, 1, 2), (1, 5)):
            mat = (a, b, q*t, h)
            det = a*h-b*q*t
            if det <= 0 or gcd(det, q) > 1:
                continue
            raw = multiply(multiply(inv, mat), W)
            assert all(x % r == 0 for x in raw)
            x, y, z, w = (n//r for n in raw)
            assert z % q == 0 and x*w-y*z == det
            count += 1
    return count


def test_ranges():
    peaks = [Q(-10), Q(-10)]
    count = 0
    for t, b, e in product((59, 125, 134), (479, 481), (59, 61)):
        t, b, e = (Q(x, 1000) for x in (t, b, e))
        h = t+e+2*b-1
        assert h >= t+Q(17, 1000)
        assert Q(7, 32)*(4*t+2*b-1) < h
        assert 2*h-b < 0
        value = -2+Q(7, 64)+2*b+2*e+6*t+max(Q(0), Q(1, 4)-2*t)
        idx = int(t > Q(1, 8))
        peaks[idx] = max(peaks[idx], value)
        count += 1
    assert peaks == [-Q(453, 8000), -Q(21, 8000)]
    return count, *(str(v) for v in peaks)


if __name__ == "__main__":
    print("Third and fifth order short weights:", *test_counts())
    print("Hecke inversion and shared factors:", *test_hecke_inversion())
    print("Conjugation tests:", test_scaling_matrices())
    print("Range tests and maxima:", *test_ranges())
