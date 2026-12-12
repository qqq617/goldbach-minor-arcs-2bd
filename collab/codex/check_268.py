"""Exact arithmetic checks for both orders of summation in note 268."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, prod

from check_254 import mobius, mobius_mean, phi, prime_factors
from check_256 import divisors
from check_258 import prefix, prime, prime_power_base


def check_rows():
    shifts = (4004, 16384, 20020, 65536, 90090, 120002)
    left = [a for a in range(12, 38) if prime(a)]
    windows = ((1, 10), (4, 10), (5, 6), (6, 6))
    direct, grouped, progressions = Counter(), Counter(), Counter()
    raw_mass, grouped_mass = Counter(), Counter()
    counts = Counter()

    for shift in shifts:
        right = [b for b in range(38, 98) if prime(b) and shift % b]
        low, high = shift // 12, shift - shift // 12
        for a, b in product(left, right):
            # Enumerate v first and the individual divisors of c second.
            for v in range(max(11, low // a + 1), (high - 1) // a + 1):
                base = prime_power_base(v)
                if base is None or (shift - a*v) % b:
                    continue
                c = (shift - a*v) // b
                assert prefix(a, 10) == 1
                for lower, upper in windows:
                    key = (shift, lower, upper, b, base)
                    for e in divisors(c):
                        if lower < e <= upper:
                            mu = mobius(e)
                            direct[key] += mu
                            raw_mass[key] += abs(mu)
                            counts["nonzero tags"] += mu != 0
                            counts["positive tags"] += mu == 1
                            counts["negative tags"] += mu == -1
                            counts["prime-power tags"] += mu != 0 and v != base
                            counts["exceptional a tags"] += mu != 0 and shift % a == 0
                            if gcd(shift, b*e) > 1:
                                assert v != base
                                counts["nonunit prime-power tags"] += mu != 0

            # Enumerate c independently, keeping the difference of prefixes.
            for c in range(1, shift // b + 1):
                n = shift - b*c
                if n % a or not low < n < high or n // a <= 10:
                    continue
                base = prime_power_base(n // a)
                if base is None:
                    continue
                if shift % a:
                    assert gcd(a, c) == 1
                for lower, upper in windows:
                    key = (shift, lower, upper, b, base)
                    weight = prefix(c, upper) - prefix(c, lower)
                    grouped[key] += weight
                    grouped_mass[key] += abs(weight)

            # Enumerate all residue rows, including nonunits for prime powers.
            for lower, upper in windows:
                for e in range(lower + 1, upper + 1):
                    q = b*e
                    assert gcd(a, q) == 1 and phi(q) == (b-1)*phi(e)
                    residue = (shift * pow(a, -1, q)) % q
                    first = max(11, low // a + 1)
                    first += (residue - first) % q
                    for v in range(first, (high - 1) // a + 1, q):
                        base = prime_power_base(v)
                        if base is not None:
                            key = (shift, lower, upper, b, base)
                            progressions[key] += mobius(e)

    assert direct == grouped == progressions
    assert all(abs(direct[k]) <= grouped_mass[k] <= raw_mass[k] for k in raw_mass)
    counts["strict triangle inequalities"] = sum(grouped_mass[k] < raw_mass[k] for k in raw_mass)
    assert all(counts[key] > 0 for key in (
        "positive tags", "negative tags", "prime-power tags", "exceptional a tags",
        "nonunit prime-power tags", "strict triangle inequalities",
    ))
    assert all(v == 0 for k, v in grouped.items() if k[1] == k[2])
    return counts


def check_sieve():
    examples = 0
    for a, b, v, c in product((13, 17, 19), (41, 47, 61), (23, 29), range(1, 43)):
        shift = a*v + b*c
        for p in (3, 5, 7, 11, 13):
            if gcd(p, 2*shift*a*c) != 1:
                continue
            roots = {(-b*pow(a, -1, p)) % p, (v*pow(c, -1, p)) % p}
            assert len(roots) == 2
            assert roots == {k for k in range(p) if (b + a*k)*(v - c*k) % p == 0}
            examples += 1

    for n in range(1, 1201):
        assert sum(Fraction(mobius(d)**2, phi(d)) for d in divisors(n)) == Fraction(n, phi(n))
    return examples


def check_windows():
    for a, b, e in product((199, 201), (479, 481), (59, 61)):
        alpha, beta, gamma = (Fraction(i, 1000) for i in (a, b, e))
        assert 1 - alpha - beta - gamma >= Fraction(257, 1000)
        assert Fraction(1, 2) - beta < gamma < Fraction(1, 16)
        assert 4*gamma < 1 - beta
        assert Fraction(2, 100) < beta - alpha
        assert Fraction(15, 32) < beta < Fraction(1, 2)
        assert beta < Fraction(63, 64) - alpha and gamma < (1 - alpha)/2


@cache
def primitive_kernel(q, m):
    local = prod(Fraction(int(m % p == 0)) - Fraction(1, p-1) for p in prime_factors(q))
    by_orthogonality = Fraction(sum(mobius(q // r)*phi(r) for r in divisors(q)
                                   if m % r == 0), phi(q))
    assert local == by_orthogonality
    return local


def check_conductors():
    comparisons = positive = negative = 0
    left, right, long_primes = (23, 29, 31), (37, 41, 43, 47), (67, 71, 79, 89)
    cases = list(product((4004, 8190, 16384, 20020), left, long_primes, right))
    # Supply true rows of both signs as well as the ambient shifts above.
    for a, v, b, c in product(left, long_primes, right, (3, 15, 21, 35, 77, 105, 143, 221)):
        cases.append((a*v + b*c, a, v, b))
    for shift, a, v, b in cases:
        n, m = a*v, shift - a*v
        assert m > 0
        if shift % b == 0:
            continue
        for lower, upper in ((0, 10), (5, 17), (7, 7), (10, 19)):
            centre = Fraction(prefix(m, upper) - prefix(m, lower), b-1)
            low_conductors = high_conductors = Fraction()
            for sign, endpoint in ((1, upper), (-1, lower)):
                for d in range(1, endpoint + 1):
                    if not mobius(d) or gcd(d, shift) > 1:
                        continue
                    assert gcd(n, b*d) == 1
                    coeff = mobius(d)*mobius_mean(endpoint // d, shift*d)
                    value = sign*primitive_kernel(b*d, m)*coeff
                    if 3*d <= endpoint:
                        low_conductors += value
                    else:
                        high_conductors += value
            expected = (prefix(m // b, upper) - prefix(m // b, lower)) if m % b == 0 else 0
            assert expected == centre + low_conductors + high_conductors
            comparisons += 1
            positive += expected > 0
            negative += expected < 0
    assert positive > 0 and negative > 0
    return comparisons, positive, negative


if __name__ == "__main__":
    stats = check_rows()
    two_roots = check_sieve()
    check_windows()
    conductor_cases, positive, negative = check_conductors()
    print(f"Validated {stats['nonzero tags']} signed divisor tags, with "
          f"{stats['prime-power tags']} higher-power and "
          f"{stats['nonunit prime-power tags']} nonunit higher-power tags.")
    print(f"Validated {stats['strict triangle inequalities']} strict groupings, "
          f"{two_roots} two-root sieves, 1200 totient identities and 8 exponent corners.")
    print(f"Validated {conductor_cases} rational conductor decompositions, "
          f"with {positive} positive and {negative} negative rows.")
