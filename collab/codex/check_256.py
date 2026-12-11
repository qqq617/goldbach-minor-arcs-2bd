"""Exact finite regrouping, unit centres and parameter checks for note 256."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, isqrt, prod

from check_254 import mobius, mobius_mean, phi, prime_factors


@cache
def divisors(n):
    small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return tuple(small + [n // d for d in reversed(small) if d * d != n])


def smooth(n, z):
    return all(p <= z for p in prime_factors(n))


def rough(n, z):
    return all(p > z for p in prime_factors(n))


def check_factorisations():
    count = 0
    for x, z in product(range(1, 401), (2, 3, 5, 11)):
        candidates = [(d, x // d) for d in divisors(x) if smooth(d, z) and rough(x // d, z)]
        u = x
        for p in prime_factors(x):
            if p <= z:
                while u % p == 0:
                    u //= p
        assert candidates == [(x // u, u)] and gcd(x // u, u) == 1
        count += 1
    return count


PRIMES = (5, 7, 11, 13)
Z, D = 3, 4
E_LO, E_HI = 2, 23


def first_weight(x1):
    # Nonconstant exact stand-in for the weight in the first integer slot.
    return 2 * x1 - 3


def right_weight(v, y):
    return (2 - v % 5) * (y % 7 - 3)


def in_window(n, shift):
    return shift // 8 < n <= shift - shift // 11


def direct_left(shift):
    rows = Counter()
    for n in range(1, shift):
        if gcd(n, shift) != 1 or not in_window(n, shift):
            continue
        for a, x1, x2 in product(PRIMES, range(2, 6), range(1, 5)):
            prefix = a * x1 * x2
            if n % prefix:
                continue
            x3 = n // prefix
            if 5 <= x3 <= 25:
                d = max(t for t in divisors(x3) if smooth(t, Z))
                rows[n, d <= D] += first_weight(x1)
    return rows


def column_left(shift):
    # Collect d with identical allowed sets of u. This keeps the x3 endpoints exact.
    rectangles = defaultdict(list)
    for d in range(1, 26):
        if smooth(d, Z):
            us = tuple(u for u in range(1, 26) if rough(u, Z) and 5 <= d * u <= 25)
            if us:
                rectangles[d <= D, us].append(d)
    rows = Counter()
    for (retained, us), ds in rectangles.items():
        alpha = Counter(a * u for a, u in product(PRIMES, us) if gcd(a * u, shift) == 1)
        beta = Counter()
        for d, x1, x2 in product(ds, range(2, 6), range(1, 5)):
            m = d * x1 * x2
            if gcd(m, shift) == 1:
                beta[m] += first_weight(x1)
        for j, m in product(alpha, beta):
            if in_window(j * m, shift):
                rows[j * m, retained] += alpha[j] * beta[m]
    return rows


@cache
def centre_prefix(limit, excluded, b):
    radical = prod(prime_factors(b))
    return sum((Fraction(mobius(h), h) * mobius_mean(limit // h, excluded * b)
                for h in divisors(radical) if h <= limit and gcd(h, excluded) == 1),
               Fraction()) / phi(b)


def check_rows():
    source_rows = right_rows = shared = shared_composite = 0
    # At shift 1282, n = 11*5*1*13 and (v,y,e) = (3,9,21) share a prime.
    for shift in (862, 1262, 1282, 1610, 1838, 2542):
        reference, columns = direct_left(shift), column_left(shift)
        assert reference == columns and {keep for _, keep in columns} == {False, True}
        source_rows += len(columns)
        for (n, retained), left_weight in reference.items():
            assert left_weight != 0
            difference = shift - n
            for v, y in product(range(2, 10), range(3, 13)):
                b = v * y
                weight = right_weight(v, y)
                if not (15 <= b <= 81) or gcd(b, shift) != 1 or weight == 0:
                    continue
                # Original quotient on the right, with no mutual coprimality on v,y,e.
                direct = 0
                if difference % b == 0:
                    for e in divisors(difference // b):
                        if E_LO < e <= E_HI:
                            direct += mobius(e)
                            if mobius(e) and gcd(e, b) > 1:
                                shared += 1
                                shared_composite += len(prime_factors(e)) > 1
                congruences = sum(mobius(e) for e in range(E_LO + 1, E_HI + 1)
                                  if gcd(e, shift) == 1 and n % (e * v * y) == shift % (e * v * y))
                assert left_weight * weight * direct == columns[n, retained] * weight * congruences
                unit = sum((Fraction(mobius(e), phi(e * v * y))
                            for e in range(E_LO + 1, E_HI + 1)
                            if gcd(e, shift) == 1 and gcd(n, e * v * y) == 1), Fraction())
                signed = (centre_prefix(E_HI, shift * n, b) - centre_prefix(E_LO, shift * n, b)
                          if gcd(n, b) == 1 else Fraction())
                assert left_weight * weight * unit == columns[n, retained] * weight * signed
                right_rows += 1
    assert shared_composite > 0
    return source_rows, right_rows, shared, shared_composite


def check_merged_modulus():
    count = 0
    # Every v*y in this rectangle lies between 15 and 72.
    for shift in (862, 1282, 2542):
        left = column_left(shift)
        factors = [(e, v, mobius(e) * (2 - v % 5))
                   for e, v in product(range(E_LO + 1, E_HI + 1), range(3, 9))
                   if gcd(e * v, shift) == 1]
        combined = Counter()
        for e, v, weight in factors:
            combined[e * v] += weight
        for n, retained in left:
            for y in range(5, 10):
                if gcd(y, shift) != 1:
                    continue
                direct = sum(w for e, v, w in factors if (shift - n) % (e * v * y) == 0)
                merged = sum(w for r, w in combined.items() if n % (r*y) == shift % (r*y))
                unit = sum((Fraction(w, phi(e*v*y)) for e, v, w in factors
                            if gcd(n, e*v*y) == 1), Fraction())
                centre = sum((Fraction(w, phi(r*y)) for r, w in combined.items()
                              if gcd(n, r*y) == 1), Fraction())
                assert (direct, unit) == (merged, centre), (shift, n, retained, y)
                count += 1
    return count


def margins(n, q1, q2, q3):
    theta = Fraction(7, 32)
    base = n + q1 + 5*q2 + 2*q3
    return (n-q1, 1-2*n-q2-2*q3, 2-theta-base, 2-2*theta*(n+q3-q2)-base)


def check_exponents():
    f = Fraction
    nominal = margins(f(".40"), f(".39"), f(".06"), f(".06"))
    assert nominal == tuple(map(f, (".01", ".02", ".57125", ".615")))
    eps = f(1, 10000)
    corners = 0
    for n, y, v, e in product(*[tuple(map(f, pair)) for pair in (
            (".395", ".403"), (".388", ".392"), (".058", ".062"), (".058", ".062"))]):
        assert all(m > t * eps for m, t in zip(margins(n, y, v, e), (1, 8, 15, 15)))
        corners += 1
    samples = 0
    for i in range(501, 800):
        t = f(i, 10000)
        q2, q3 = sorted((t, f(".06")), reverse=True)
        assert min(margins(f(".40"), f(".45")-t, q2, q3)) > 0
        samples += 1
    merged_samples = 0
    for i in range(501, 1400):
        t = f(i, 10000)
        first, second, third, fourth = margins(f(".40"), f(".45")-t, f(".06")+t, f(0))
        assert (first, second, third, fourth) == (
            t-f(".05"), f(".14")-t, 2-f("1.36875")-4*t, 2-f("1.29875")-f("3.5625")*t)
        assert min(first, second, third, fourth) > 0
        merged_samples += 1
    return corners, samples, merged_samples


if __name__ == "__main__":
    print("Canonical prime-power partitions:", check_factorisations())
    print("Left rows, labelled right rows, shared-prime solutions, shared composite e:", *check_rows())
    print("Merged-modulus rows with exact unit centres:", check_merged_modulus())
    print("Parameter corners, three-column and merged-column interior splits:", *check_exponents())
