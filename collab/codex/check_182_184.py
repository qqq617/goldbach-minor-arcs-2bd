"""Exact finite checks for the factored phase, prime groups and signed cutoff."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, log, prod

from check_172_175 import factor, mobius, primes_through
from check_176_178 import phi
from check_179_181 import divisors, truncated_weight


def crt_phase(shift, delta, u1, u2, k, r, w):
    q1, q2 = delta * k, delta * r * w
    first = shift * pow(u1, -1, q1) % q1
    second = shift * pow(u2, -1, q2) % q2
    assert (second - first) % delta == 0
    step = (second - first) // delta * pow(k, -1, r * w) % (r * w)
    residue = first + q1 * step
    assert (residue * u1 - shift) % q1 == (residue * u2 - shift) % q2 == 0
    return Fraction(residue, q1 * r * w) - Fraction(shift, q1 * u1 * r * w)


def check_completion_phase():
    phases = shared = crossed = diagonal = 0
    for shift, delta in product((211, -503), (1, 2, 3)):
        for u1, u2 in product((2, 3, 5, 7, 11), repeat=2):
            if u1 == u2 or (u1 - u2) % delta:
                continue
            t = (u1 - u2) // delta
            for short in (1, 2, 3, 5, 6, 7):
                k, r = 37 * short, 31
                if not mobius(delta * k) or gcd(delta * k, u1) != 1:
                    continue
                phases_by_w = {}
                for w in (1, 2, 3, 5, 6, 7, 10):
                    if not mobius(delta * r * w) or gcd(k, r * w) != 1:
                        continue
                    if gcd(u2, delta * r * w) != 1:
                        continue
                    phases_by_w[w] = crt_phase(shift, delta, u1, u2, k, r, w)
                for w, wp in product(phases_by_w, repeat=2):
                    modulus = u1 * r * w * wp
                    inverse = pow(u2 * k, -1, modulus)
                    for h, hp in ((1, 1), (2, 1), (-1, -2), (-2, 1)):
                        j = shift * t * (h * wp - hp * w)
                        observed = h * phases_by_w[w] - hp * phases_by_w[wp]
                        assert (observed - Fraction(j * inverse, modulus)).denominator == 1
                        assert 4 * gcd(j, modulus) <= (
                            u1 * gcd(j, r) * (gcd(j, w) + gcd(j, wp)) ** 2
                        )
                        phases += 1
                        shared += w != wp and gcd(w, wp) > 1
                        crossed += (w % u1 == 0 or k % u2 == 0)
                        diagonal += j == 0
    assert shared and crossed and 0 < diagonal < phases
    return phases, shared, crossed, diagonal


def check_exponents():
    f = Fraction

    def margins(b, u):
        return 1 - 2*b - f(1, 16), 1 - 5*u/4 - 7*b/4 - f(1, 8)

    assert margins(f(29, 64), f(1, 16)) == (f(1, 32), f(1, 256))
    assert margins(f(11, 25), f(1, 12)) == (f(23, 400), f(1, 1200))
    assert margins(f(15, 32), f(1, 24)) == (0, f(1, 384))
    assert margins(f(51, 112), f(1, 16))[1] == 0
    assert f(1, 2) - f(15, 32) == f(1, 32)
    assert 0.04 < (1 - (1 + log(log(2))) / log(2)) / 2
    # Strict gaps absorb the fixed log powers in F_b as well as integer parts.
    b_lo, b_hi = f(445, 1000), f(450, 1000)
    assert f(7, 16) < b_lo < b_hi < f(29, 64)
    assert f(32, 1000) < f(1, 2) - b_hi
    assert f(1, 2) - b_lo < f(58, 1000) < f(60, 1000) < f(1, 16)
    assert f(1, 2) - b_lo < f(28+31, 1000) < f(29+32, 1000) < f(1, 16)


def check_left_groups():
    cutoff = 13
    counts = Counter()
    for size in range(1, 6):
        for roots in combinations((5, 7, 11, 13, 17, 19, 23, 29), size):
            a = prod(roots)
            if a <= cutoff:
                continue
            k = sum(r <= cutoff for r in roots)
            assert truncated_weight(a, cutoff) == k - 1
            counts[size, k] += 1
    assert {j for j, k in counts} == set(range(1, 6))
    assert {k for j, k in counts} >= {0, 1, 2, 3}
    return sum(counts.values()), len(counts)


def check_right_cutoffs():
    cases = positive = negative = endpoints = 0
    for low, high in ((5, 13), (7, 23), (11, 55)):
        assert low * low > high
        for c in range(1, 3001):
            critical = [e for e in divisors(c) if low < e <= high and mobius(e)]
            tail = -sum(mobius(e) for e in critical)
            assert truncated_weight(c, high) - truncated_weight(c, low) == tail
            if all(r > low for r in factor(c)):
                assert tail == sum(low < r <= high for r in factor(c))
            if c > high and len(critical) == 1:
                positive += tail == 1
                negative += tail == -1
            endpoints += low in divisors(c) or high in divisors(c)
            cases += 1
    assert positive and negative and endpoints
    return cases, positive, negative


def check_original_rows():
    cutoff = 23
    right = {29: 13, 31: 9, 37: 7}
    centers = rows = groups = 0
    j_seen, signs = set(), set()
    for shift in (2520, 3102, 4010, 6216, 385*29 + 31*37, 41*43 + 37*15*47):
        primes = primes_through(shift // (cutoff + 1))
        actual, short, critical = Counter(), Counter(), Counter()
        for a in range(cutoff + 1, 501):
            roots = factor(a)
            if min(roots) <= 4 or not mobius(a):
                continue
            j, k = len(roots), sum(r <= cutoff for r in roots)
            for p in primes:
                n = a * p
                if p <= cutoff or n >= shift - 900 or gcd(n, shift) != 1:
                    continue
                for b, low in right.items():
                    if shift % b == 0:
                        continue
                    # Compare the two principal-character expressions even off the AP.
                    center = sum(Fraction(mobius(e), phi(b * e))
                                 for e in range(1, low + 1)
                                 if gcd(e, shift) == 1 and gcd(n, b * e) == 1)
                    regrouped = sum(Fraction(mobius(e), phi(e))
                                    for e in range(1, low + 1) if gcd(e, shift*n) == 1)
                    assert center == Fraction(int(n % b != 0), b-1) * regrouped
                    centers += 1
                    key = (b, p, j, k)  # Thus log b and log p stay as formal labels.
                    reflection = shift - n
                    if reflection % b == 0:
                        c = reflection // b
                        actual[key] -= truncated_weight(a, cutoff) * truncated_weight(c, cutoff)
                        rows += 1
                        j_seen.add(j)
                    for e in range(1, cutoff + 1):
                        if reflection % (b * e):
                            continue
                        assert gcd(e, shift) == 1
                        value = (k - 1) * mobius(e)
                        if e <= low:
                            short[key] += value
                        else:
                            critical[key] += value
                            if value and k == 0:
                                signs.add(value)
        for key in actual.keys() | short.keys() | critical.keys():
            assert actual[key] - short[key] == critical[key]
            groups += 1
    assert j_seen >= {1, 2, 3} and signs == {-1, 1}
    return rows, groups, centers


if __name__ == "__main__":
    check_exponents()
    print("CRT phase pairs, shared short factors, crossed primes, diagonal:", *check_completion_phase())
    print("Left factorizations, distinct groups:", *check_left_groups())
    print("Right cutoffs, unique positive and negative coefficients:", *check_right_cutoffs())
    print("Original rows, labeled identities, unit centers:", *check_original_rows())
