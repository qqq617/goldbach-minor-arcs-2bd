"""Exact finite checks for the cofactor identities and original prime rows in note 259."""

from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import factorial, gcd, isqrt, prod

from check_254 import mobius, prime_factors
from check_256 import divisors
from check_258 import prefix, prime, prime_power_base


def remove_full_powers(n, primes):
    for p in primes:
        while n % p == 0:
            n //= p
    return n


def subset_products(primes):
    for count in range(len(primes) + 1):
        for subset in combinations(primes, count):
            yield prod(subset), (-1) ** count


@cache
def cutoff_from_tags(n, cutoff, primes):
    residual = remove_full_powers(n, primes)
    if not primes:
        return prefix(residual, cutoff)
    total = 0
    for d in divisors(residual):
        coefficient = sum(sign for q, sign in subset_products(primes) if d*q <= cutoff)
        if d > cutoff or d*prod(primes) <= cutoff:
            assert coefficient == 0
        total += mobius(d)*coefficient
    return total


def check_divisors():
    singles = multiple = repeated = lower_equal = upper_equal = 0
    for n in range(2, 1201):
        factors = prime_factors(n)
        cutoffs = {1, 2, 6, 13, 24, isqrt(n), n - 1, n}
        for cutoff in cutoffs:
            for p in factors:
                residual = remove_full_powers(n, (p,))
                exact = sum(mobius(d) for d in divisors(residual) if d <= cutoff < p*d)
                assert exact == prefix(n, cutoff)
                singles += 1
                repeated += n % (p*p) == 0
            for size in range(1, len(factors) + 1):
                for tags in combinations(factors, size):
                    assert cutoff_from_tags(n, cutoff, tags) == prefix(n, cutoff)
                    residual = remove_full_powers(n, tags)
                    q = prod(tags)
                    lower_equal += cutoff % q == 0 and residual % (cutoff // q) == 0
                    upper_equal += residual % cutoff == 0
                    multiple += size >= 2
    assert min(multiple, repeated, lower_equal, upper_equal) > 0
    return singles, multiple, repeated, lower_equal, upper_equal


def check_common_divisors():
    checked = shared_dw = split_all = 0
    band = {3, 5, 7}
    for m in range(2, 451):
        prime_set = set(prime_factors(m))
        k = len(prime_set & band)
        for q in prime_set:
            t = remove_full_powers(m, (q,))
            power = m // t
            for d in divisors(t):
                w = t // d
                hits_d = band.intersection(prime_factors(d))
                hits_w = band.intersection(prime_factors(w))
                assert len(hits_d) + len(hits_w) <= 2*k
                shared_dw += bool(hits_d & hits_w)
                for h in divisors(m):
                    h1 = gcd(h, power)
                    h2 = gcd(h // h1, d)
                    h3 = h // (h1*h2)
                    assert h == h1*h2*h3 and power % h1 == d % h2 == w % h3 == 0
                    split_all += min(h1, h2, h3) > 1
                    checked += 1
    assert shared_dw and split_all
    return checked, shared_dw, split_all


def check_rows():
    # Model windows with small integer cutoffs. Keep both logarithms symbolic.
    band = {2, 3, 5, 7, 11}
    raw, reconstructed = Counter(), Counter()
    rows = rich = nonzero_rich = common = powers = 0
    cutoff = 10
    for shift in (1274, 2310, 3780, 6930, 11088):
        lo = shift // 11
        ceiling = isqrt(shift)
        bs = tuple(b for b in range(13, ceiling + 1) if prime(b) and shift % b != 0)
        for n in range(lo + 1, shift - lo):
            for b in bs:
                if (shift - n) % b:
                    continue
                c = (shift - n) // b
                for a in divisors(n):
                    v = n // a
                    if not (cutoff < a <= 95 and v > cutoff):
                        continue
                    p = prime_power_base(v)
                    if p is None:
                        continue
                    left = tuple(sorted(band.intersection(prime_factors(a))))
                    right = tuple(sorted(band.intersection(prime_factors(c))))
                    key = (shift, p, b, min(2, len(left)), min(2, len(right)))
                    value = prefix(a, cutoff)*prefix(c, cutoff)
                    raw[key] += value
                    rows += 1
                    powers += p != v
                    common += gcd(a, c) > 1
                    rich += min(len(left), len(right)) >= 2
                    nonzero_rich += min(len(left), len(right)) >= 2 and value != 0
        for a in range(cutoff + 1, 96):
            for b in bs:
                for c in range(1, (shift - lo - 1) // b + 1):
                    n = shift - b*c
                    if n >= shift - lo or n % a:
                        continue
                    v = n // a
                    if v <= cutoff:
                        continue
                    p = prime_power_base(v)
                    if p is None:
                        continue
                    left = tuple(sorted(band.intersection(prime_factors(a))))[:2]
                    right = tuple(sorted(band.intersection(prime_factors(c))))[:2]
                    key = (shift, p, b, len(left), len(right))
                    reconstructed[key] += (
                        cutoff_from_tags(a, cutoff, left)*cutoff_from_tags(c, cutoff, right)
                    )
    assert dict(raw) == dict(reconstructed) and min(nonzero_rich, common, powers) > 0
    return rows, len(raw), rich, nonzero_rich, common, powers


def check_mellin_and_margins():
    products = 0
    for n in range(2, 401):
        for exponent in (1, 2):
            factors = prime_factors(n)
            exact = sum(Fraction(mobius(d), d**exponent) for d in divisors(n))
            assert exact == prod(1 - Fraction(1, p**exponent) for p in factors)
            products += 1
    # log(x) = 2 atanh((x-1)/(x+1)). The first omitted term divided by
    # 1-r^2 bounds the positive tail at r=1/3, giving rational bounds for log(2).
    r = Fraction(1, 3)
    log2_lower = 2*sum(r**(2*j + 1)/(2*j + 1) for j in range(8))
    log2_upper = log2_lower + 2*r**17/(17*(1 - r*r))
    t = (1 - log2_upper)/(1 + log2_upper)
    minus_loglog2_lower = 2*(t + t**3/3)
    d0_lower = (1 - (1 - minus_loglog2_lower)/log2_lower)/2
    assert d0_lower > Fraction(17, 400)
    assert sum(Fraction(8**j, factorial(j)) for j in range(12)) > 2000
    z = Fraction(1, 2000)
    assert 2*d0_lower - Fraction(1, 16) > Fraction(1, 50)
    assert d0_lower - (6*z + 8*z) > Fraction(1, 30)
    assert d0_lower - (Fraction(1, 64) + 6*z + 16*z) > Fraction(1, 64)
    # Decimal output only displays the margins already certified above.
    with localcontext() as ctx:
        ctx.prec = 48
        one = Decimal(1)
        log2 = Decimal(2).ln()
        d0 = (one - (one + log2.ln()) / log2) / 2
        z = one / 2000
        bias = 3*z
        gamma = 2*bias + z*(one/z).ln()
        gamma_star = one/64 + 2*bias + 2*z*(one/z).ln()
        assert 2*d0 - one/16 > one/50
        assert d0 - gamma > one/30
        assert d0 - gamma_star > one/64
        print(f"Logarithmic margins: {2*d0 - one/16:.8f}, {d0-gamma:.8f}, {d0-gamma_star:.8f}")
    return products


def check_error_allocation():
    # Test both rearrangements in (14) for nonnegative rational divisor weights.
    # r*t=h can count the same (d,k) several times when d and k share primes.
    checked = overlaps = 0
    for cap in (48, 95, 170):
        for cutoff in (5, 11, 18):
            weights = [Fraction(0)] + [
                Fraction(1, 1 + abs(2*d - (2*cutoff + 1))) for d in range(1, cap + 1)
            ]
            envelope = [sum(weights[d] for d in divisors(m)) for m in range(1, cap + 1)]
            for h in range(1, 28):
                direct_count = sum(envelope[m-1] for m in range(h, cap + 1, h))
                direct_harmonic = sum(envelope[m-1]/m for m in range(h, cap + 1, h))
                allocated_count = allocated_harmonic = Fraction(0)
                for r in divisors(h):
                    t = h // r
                    for d in range(r, cap + 1, r):
                        allocated_count += weights[d]*(cap // (d*t))
                        allocated_harmonic += sum(weights[d]/(d*k) for k in range(t, cap//d + 1, t))
                assert direct_count <= allocated_count and direct_harmonic <= allocated_harmonic
                if h == 1:
                    assert direct_count == allocated_count and direct_harmonic == allocated_harmonic
                overlaps += direct_count < allocated_count
                checked += 1
    assert overlaps
    return checked, overlaps


if __name__ == "__main__":
    print("Single tags, multiple tags, repeated powers, lower and upper equalities:", check_divisors())
    print("Shared-divisor allocations, overlapping primes, three nontrivial factors:", check_common_divisors())
    print("Rows, coefficient groups, two-sided rows, nonzero two-sided rows, shared gcd, prime powers:", check_rows())
    print("Exact Mellin products:", check_mellin_and_margins())
    print("Perron-error divisor allocations, strict overcounts:", check_error_allocation())
