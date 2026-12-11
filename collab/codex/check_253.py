"""Check the divisor progressions, the double switch and the least prime factor sieve."""

from itertools import combinations, product
from math import fsum, gcd, isclose, log, prod

from check_243_246 import (
    A, LARGE, LEFT_TAGS, PRIME_P, central, central_interval, right_columns,
)


def check_progressions():
    right, _ = right_columns()
    b_window = range(173, 284)
    rows = set()
    for c, b in product(right, b_window):
        n = A - b*c
        if not central(n) or gcd(n, A) != 1:
            continue
        for a in LEFT_TAGS:
            if n % a:
                continue
            for p in PRIME_P:
                big, remainder = divmod(n, a*p)
                if not remainder and 10*big > 11*p:
                    rows.add((a, p, big, b, c))

    def progression(lo, hi, coefficient, modulus):
        if gcd(coefficient, modulus) != 1:
            return ()
        residue = A * pow(coefficient, -1, modulus) % modulus
        return range(lo + (residue-lo) % modulus, hi + 1, modulus)

    assert any(b % 7 == 0 and c % 7 == 0 for _, _, _, b, c in rows)
    for d in (1, 3, 7, 9):
        b_test, big_test = set(), set()
        for a, p, c in product(LEFT_TAGS, PRIME_P, right):
            ap = a*p
            if gcd(ap*c*d, A) != 1:
                continue
            low, high = central_interval(ap)
            low = max(low, (11*p)//10 + 1)
            for big in progression(low, high, ap, c*d):
                b = (A - ap*big)//c
                if b in b_window and gcd(ap*big, A) == 1:
                    b_test.add((a, p, big, b, c))
            for b in progression(b_window.start, b_window.stop-1, c, ap*d):
                big = (A - b*c)//ap
                if low <= big <= high and gcd(ap*big, A) == 1:
                    big_test.add((a, p, big, b, c))
        assert b_test == {row for row in rows if row[3] % d == 0}
        assert big_test == {row for row in rows if row[2] % d == 0}
    return rows, right


def check_switch(rows, right):
    primes = set(LARGE)

    def rough(n):
        return all(n % q for q in (2, 3, 5))

    masses = {key: [] for key in ("prime_prime", "composite_composite",
                                  "rough_prime", "composite_rough")}
    prime_hits = [0, 0]
    for _a, p, big, b, c in sorted(rows):
        assert 5 < min(big, b) and max(big, b) < LARGE[-1]
        w = right[c] * log(p*big) * log(b)
        big_composite = rough(big) and big not in primes
        if big in primes and b in primes:
            masses["prime_prime"].append(w)
            prime_hits[int(w < 0)] += 1
        if big_composite and rough(b) and b not in primes:
            masses["composite_composite"].append(w)
        if rough(big) and b in primes:
            masses["rough_prime"].append(w)
        if big_composite and rough(b):
            masses["composite_rough"].append(w)
    assert all(masses.values()) and prime_hits == [13, 8]
    assert isclose(fsum(masses["prime_prime"])-fsum(masses["composite_composite"]),
                   fsum(masses["rough_prime"])-fsum(masses["composite_rough"]),
                   rel_tol=1e-12, abs_tol=1e-8)
    print(f"{len(rows)} labelled integer rows, prime hits {prime_hits}, "
          f"{len(masses['composite_composite'])} rough composite pairs")


def check_least_factor(rows):
    small_primes = [q for q in LARGE if q <= 23]
    phases = {q: (-1)**i for i, q in enumerate(small_primes) if q > 5}
    coefficients = {}
    for q, phase in phases.items():
        smaller = [r for r in small_primes if r < q]
        for size in range(len(smaller) + 1):
            for factors in combinations(smaller, size):
                divisor = q * prod(factors)
                assert divisor not in coefficients
                coefficients[divisor] = phase * (-1)**size

    values = {value for _, _, big, b, _ in rows for value in (big, b)}
    observed = set()
    for value in values:
        least = next((q for q in small_primes if value % q == 0), None)
        if least in phases:
            observed.add(least)
        weighted_sum = sum(c for d, c in coefficients.items() if value % d == 0)
        assert weighted_sum == phases.get(least, 0)
    assert len(observed) >= 2
    print(f"Least-factor sieve agrees at {len(values)} distinct slot values")


if __name__ == "__main__":
    sample_rows, sample_right = check_progressions()
    check_switch(sample_rows, sample_right)
    check_least_factor(sample_rows)
