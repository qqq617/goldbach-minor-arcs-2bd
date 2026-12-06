"""Finite identities for the two semiprimes, interval masses and weighted pairing."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import exp, gcd, isclose, log, prod

from check_172_175 import factor, mobius, primes_through
from check_179_181 import divisors


def check_divisor_weights():
    # Exponents of each prime give the coefficients of its formal logarithm.
    comparisons = 0
    for p, big in combinations(primes_through(71), 2):
        v = p * big
        for cutoff in (1, p - 1, p, big - 1):
            for prime in (p, big):
                actual = -sum(mobius(d) * factor(v // d).get(prime, 0)
                              for d in divisors(v) if d > cutoff)
                expected = int(prime == p) + int(prime == big and p > cutoff)
                assert actual == expected
                comparisons += 1
        for lo, hi in ((p - 1, p), (p, big), (p - 1, big), (big, v)):
            for prime in (p, big):
                actual = -sum(mobius(h) * factor(v // h).get(prime, 0)
                              for h in divisors(v) if lo < h <= hi)
                expected = int(prime == big and lo < p <= hi)
                expected += int(prime == p and lo < big <= hi)
                assert actual == expected
                comparisons += 1
    gamma = 2 / (2 + 3 * exp(1))
    assert isclose(log((2 / 3) * (1 - gamma) / gamma), 1)
    return comparisons


def right_parents():
    # Rational additive values stand for the logarithms in the transport test.
    gamma = 2 / (2 + 3 * exp(1))
    markers = {p: 1 for p in primes_through(35) if p > 15}
    for r, s in combinations(primes_through(35), 2):
        e = r * s
        if 15 < e <= 35 and e % 2 and gamma < log(r) / log(e) <= 0.4:
            markers[e] = -1
    assert {e for e, sign in markers.items() if sign < 0} == {21, 33}
    primes = [p for p in primes_through(71) if p > 35]
    parents = {}
    for b, (e, sign), (h, u) in product((73, 79, 83, 89, 97, 101, 103),
                                        markers.items(), combinations(primes, 2)):
        numerator = (u if 37 < h <= 67 else 0) + (h if 37 < u <= 67 else 0)
        if not numerator:
            continue
        m = b * e * h * u
        factors = factor(m)
        assert b == max(factors)
        assert e == prod(p**k for p, k in factors.items() if p <= 35)
        assert sign == (-1)**sum(factors.values()) and m not in parents
        parents[m] = sign * Fraction(b * numerator, h + u)
    return parents


def left_weight(v, cutoff, roughness):
    factors = factor(v)
    if len(factors) != 2 or sum(factors.values()) != 2:
        return 0, False
    p, big = sorted(factors)
    if p <= roughness or big <= cutoff:
        return 0, False
    return p + (big if p > cutoff else 0), p > cutoff


def check_pairing(parents):
    pairs = blocks = single_hits = double_hits = 0
    for shift in range(9000002, 9000602, 6):
        for a in (37, 41, 43):
            if shift % a == 0:
                continue
            cells = defaultdict(dict)
            for m, weight in parents.items():
                if not (shift <= 3 * m <= 2 * shift and (shift - m) % a == 0
                        and gcd(shift, m) == 1):
                    continue
                v = (shift - m) // a
                if min(factor(v)) > 7:
                    cells[m // 1200000][m] = weight
            for cell in cells.values():
                blocks += 1
                left = {m: left_weight((shift - m) // a, 23, 7) for m in cell}
                plus = sorted(m for m in cell if cell[m] > 0)
                minus = sorted(m for m in cell if cell[m] < 0)
                remaining = {m: abs(weight) for m, weight in cell.items()}
                cross = weighted = 0
                i = j = 0
                while i < len(plus) and j < len(minus):
                    m, n = plus[i], minus[j]
                    mass = min(remaining[m], remaining[n])
                    assert mass > 0 and 0 < abs(m - n) < 1200000
                    assert (m - n) % (2 * a) == 0
                    w1, hit1 = left[m]
                    w2, hit2 = left[n]
                    weighted += mass * (w1 - w2)
                    if hit1 != hit2:
                        cross += mass if hit1 else -mass
                        single_hits += 1
                    double_hits += int(hit1 and hit2)
                    remaining[m] -= mass
                    remaining[n] -= mass
                    i += int(remaining[m] == 0)
                    j += int(remaining[n] == 0)
                    pairs += 1
                assert sum(remaining.values()) == abs(sum(cell.values()))
                for m, mass in remaining.items():
                    signed = mass if cell[m] > 0 else -mass
                    weighted += signed * left[m][0]
                    cross += signed * left[m][1]
                assert weighted == sum(weight * left[m][0] for m, weight in cell.items())
                assert cross == sum(weight * left[m][1] for m, weight in cell.items())
    assert pairs and single_hits and double_hits
    return blocks, pairs, single_hits, double_hits


def check_interval_moments():
    checks = 0
    period = 72
    for q, residue in ((1, 0), (5, 3), (15, 7), (25, 6)):
        values = [((7 * n * n + 3 * n + 1) % 11 - 5) * int(n % q == residue)
                  for n in range(period)]
        correlation = [sum(x * values[(n + s) % period] for n, x in enumerate(values))
                       for s in range(period)]
        for width in (1, 2, 3, 4, 6, 8, 12):
            sums = [sum(values[(start + j) % period] for j in range(width))
                    for start in range(period)]
            second = sum((width - abs(s)) * correlation[s % period]
                         for s in range(1 - width, width))
            assert sum(s * s for s in sums) == second
            shifted = [sum(abs(sums[j]) for j in range(o, period, width))
                       for o in range(width)]
            assert sum(shifted) == sum(map(abs, sums))
            checks += 1
    return checks


def check_rough_progressions():
    checks = 0
    small = (2, 3, 5, 7)
    for shift, a in product((480, 722, 1006), (3, 11, 13)):
        for m in range(1, shift):
            if gcd(m, shift) > 1 or (shift - m) % a:
                continue
            v = (shift - m) // a
            hits = sum(v % p == 0 for p in small)
            for depth in (1, 2, 4):
                direct = by_modulus = 0
                for size in range(depth + 1):
                    for group in combinations(small, size):
                        d = prod(group)
                        direct += (-1)**size * int(v % d == 0)
                        by_modulus += (-1)**size * int(gcd(a * d, shift) == 1
                                                      and (shift - m) % (a * d) == 0)
                assert direct == by_modulus
                if hits <= depth:
                    assert direct == int(hits == 0)
                checks += 1
    return checks


def check_diagonals_and_roots():
    diagonals = roots = 0
    for multiplier in (11 * 17, 73 * 21 * 41):
        for p, big in combinations(primes_through(109), 2):
            product_value = multiplier * p * big
            for shift in (3 * product_value // 2, 2 * product_value, 3 * product_value):
                for ratio in (2, 3, 5):
                    if shift <= 3 * product_value <= 2 * shift and big <= ratio * p:
                        assert ratio * 3 * multiplier * p**2 >= shift
                        assert 3 * multiplier * p**2 <= 2 * shift
                        diagonals += 1
        for shift in (700, 1158):
            for r in primes_through(127):
                if r > 2 and gcd(shift * multiplier, r) == 1:
                    bad = [u for u in range(r) if u * (shift - multiplier * u) % r == 0]
                    assert bad == [0, shift * pow(multiplier, -1, r) % r]
                    roots += 1
    f = Fraction
    assert f(".450") + f(".059") + f(".493") / 2 < f(".76")
    assert f(".074") + f(".927") / 2 < f(".76")
    assert 2 * f(".074") + 2 * f(".001") == f(".150")
    assert f(".074") + 2 * f(".001") == f(".076") < f(".4445")
    return diagonals, roots


if __name__ == "__main__":
    print("Formal prime-log coefficients:", check_divisor_weights())
    rows = right_parents()
    print("Distinct right parents:", len(rows))
    print("Cells, matched pieces, single hits, double hits:", *check_pairing(rows))
    print("Finite interval moment and grid identities:", check_interval_moments())
    print("Roughness and lifted progression identities:", check_rough_progressions())
    print("Diagonal cutoffs and sieve root counts:", *check_diagonals_and_roots())
