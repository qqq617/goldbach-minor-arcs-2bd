"""Exact finite checks for the periodic kernels and original prime rows in 179–181."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, lcm, prod

from check_172_175 import factor, mobius, primes_through
from check_176_178 import phi


@cache
def divisors(n):
    values = [1]
    for p, exponent in factor(n).items():
        values = [d * p**j for d in values for j in range(exponent + 1)]
    return tuple(sorted(values))


@cache
def truncated_weight(n, cutoff):
    return -sum(mobius(d) for d in divisors(n) if d <= cutoff)


@cache
def centered_column(q, u, shift):
    return tuple(phi(q) * int((m*u - shift) % q == 0) - int(gcd(m*u, q) == 1)
                 for m in range(q))


def check_covariance_and_phase():
    moduli = (2, 3, 5, 6, 7, 10, 14, 15, 21, 30, 35)
    short_primes = (2, 3, 5, 7, 11, 13)
    covariances = phases = shared = crossed = 0
    for shift in (11, 2179, -3974):
        labels = [(q, u) for q in moduli for u in short_primes
                  if gcd(q, shift*u) == 1 and shift % u]
        for (q1, u1), (q2, u2) in product(labels, repeat=2):
            delta, period = gcd(q1, q2), lcm(q1, q2)
            first = centered_column(q1, u1, shift)
            second = centered_column(q2, u2, shift)
            summed = sum(first[m % q1] * second[m % q2] for m in range(period))
            observed = Fraction(summed, period * phi(q1) * phi(q2))
            compatible = (u1 - u2) % delta == 0
            assert observed == (int(compatible) - Fraction(1, phi(delta))) / period
            covariances += 1
            if not compatible or u1 == u2:
                continue
            residue = next(m for m in range(period) if (m*u1-shift) % q1 == 0
                           and (m*u2-shift) % q2 == 0)
            k1, k2 = q1 // delta, q2 // delta
            inverse = pow(delta*u2*k1, -1, u1*k2)
            phase = (Fraction(shift, delta*u1*k1*k2)
                     + Fraction(shift*(u1-u2)*inverse, u1*k2))
            assert (Fraction(residue, period) - phase).denominator == 1
            phases += 1
            shared += delta > 1
            crossed += k2 % u1 == 0 or k1 % u2 == 0
    assert shared and crossed
    return covariances, phases, shared, crossed


def check_primitive_lift():
    count = 0
    for q in range(2, 101):
        if not mobius(q):
            continue
        for shift in (42, 115, 128):
            if gcd(q, shift) != 1:
                continue
            for n in range(q):
                local = prod(int((n-shift) % p == 0) - Fraction(int(n % p != 0), p-1)
                             for p in factor(q))
                lifted = 0
                for k in divisors(q):
                    r = q // k
                    if gcd(n, k) == 1:
                        center = Fraction(int(gcd(n, r) == 1), phi(r))
                        lifted += Fraction(mobius(k), phi(k)) * (int((n-shift) % r == 0) - center)
                assert local == lifted
                count += 1
    return count


def check_tagged_cofactors():
    tags = (3, 5, 7, 11)
    count = several = 0
    for a in range(12, 1301):
        marked = [u for u in tags if a % u == 0]
        if not marked or any(a % (u*u) == 0 for u in marked):
            continue
        for cutoff in (11, 17, 29):
            if a <= cutoff:
                continue
            for g in divisors(gcd(a, 2**5 * 13)):
                if g > cutoff or not mobius(g):
                    continue
                total = 0
                for u in marked:
                    v = a // (g*u)
                    base = g*v
                    assert g*u*v == a and gcd(u, base) == 1
                    multiplicity = 1 + sum(base % s == 0 for s in tags)
                    tagged = truncated_weight(base, cutoff) - truncated_weight(base, cutoff//u)
                    assert multiplicity == len(marked) and tagged == truncated_weight(a, cutoff)
                    total += Fraction(tagged, multiplicity)
                assert total == truncated_weight(a, cutoff)
                count += 1
                several += len(marked) > 1
    assert several
    return count, several


def check_unit_centers():
    count = 0
    for shift in (60, 126, 210, 330):
        for n in range(1, shift):
            for cutoff in (5, 13, 19):
                for b in (23, 29):
                    original = regrouped = 0
                    for e in range(1, cutoff + 1):
                        g = gcd(e, shift)
                        q = b * (e//g)
                        if n % g == 0 and gcd(n//g, q) == 1:
                            original += Fraction(mobius(e), phi(q))
                    if n % b:
                        for g in divisors(gcd(shift, n)):
                            if g <= cutoff and mobius(g):
                                inner = sum(Fraction(mobius(s), phi(s)) for s in range(1, cutoff//g + 1)
                                            if gcd(s, shift*n) == 1)
                                regrouped += Fraction(mobius(g), b-1) * inner
                    assert original == regrouped
                    count += 1
    return count


def check_forced_divisor():
    count = nonzero = upper_endpoint = 0
    for n in range(2, 2401):
        factors = factor(n)
        for y, z in ((2, 5), (3, 7), (5, 11)):
            s = prod(p**j for p, j in factors.items() if p <= y)
            if s == 1 or any(y < p <= z for p in factors):
                continue
            t = n // s
            for cutoff in (11, 13, 23, 36):
                if n <= cutoff:
                    continue
                terms = {d: mobius(d) * sum(mobius(j) for j in divisors(s) if j*d <= cutoff)
                         for d in divisors(t) if d*s > cutoff and d <= cutoff}
                assert -truncated_weight(n, cutoff) == sum(terms.values())
                if truncated_weight(n, cutoff):
                    assert any(terms.values())
                    nonzero += 1
                upper_endpoint += bool(terms.get(cutoff))
                count += 1
    assert nonzero and upper_endpoint
    return count, nonzero, upper_endpoint


def cofactor_class(v):
    primes = factor(v)
    if any(3 < p <= 11 for p in primes):
        return "tagged"
    if any(p <= 3 for p in primes):
        return "small"
    return "rough"


def check_original_prime_rows():
    cutoff, upper, min_prime = 13, 130, 17
    shifts = range(1200, 2401, 40)
    primes = primes_through(max(shifts) // (cutoff + 1))
    p_set = {p for p in primes if p > min_prime}
    right_primes = [b for b in primes if 28 < b <= 43]
    rows = 0
    classes_seen = set()
    for shift in shifts:
        original = Counter()
        for n in range(1, shift):
            left_primes = [p for p in divisors(n) if p in p_set and cutoff < n//p <= upper]
            for b in right_primes:
                if (shift-n) % b == 0:
                    for p in left_primes:
                        original[b, p] += truncated_weight(n, cutoff) * truncated_weight(shift-n, cutoff)
        parts = defaultdict(Counter)
        for a in range(cutoff + 1, upper + 1):
            for p in primes:
                if a*p >= shift:
                    break
                if p <= min_prime:
                    continue
                for b in right_primes:
                    c, remainder = divmod(shift-a*p, b)
                    if remainder:
                        continue
                    labels = cofactor_class(a), cofactor_class(c)
                    weight = truncated_weight(a, cutoff) * truncated_weight(c, cutoff)
                    parts[labels][b, p] += weight
                    if weight:
                        classes_seen.add(labels)
                    rows += 1
        reconstructed = Counter()
        for piece in parts.values():
            reconstructed.update(piece)
        assert original == reconstructed
    assert len(classes_seen) == 9
    return rows, len(classes_seen)


if __name__ == "__main__":
    print("Covariances, phases, shared moduli, crossed divisibilities:", *check_covariance_and_phase())
    print("Primitive lifts:", check_primitive_lift())
    print("Marked decompositions, including multiple choices:", *check_tagged_cofactors())
    print("Regrouped unit centers:", check_unit_centers())
    print("Forced-divisor identities, nonzero weights, upper endpoints:", *check_forced_divisor())
    print("Original arithmetic rows, types with nonzero weight:", *check_original_prime_rows())
