"""Exact finite checks for note 258, using small integer windows."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import factorial, gcd, isqrt

from check_254 import mobius, prime_factors
from check_256 import divisors


@cache
def prefix(c, cutoff):
    return sum(mobius(e) for e in divisors(c) if e <= cutoff)


def prime(n):
    return n >= 2 and prime_factors(n) == (n,)


def prime_power_base(v):
    factors = prime_factors(v)
    return factors[0] if len(factors) == 1 else None


def compare_leaf():
    # Keys keep the two logarithms symbolic even on higher prime powers.
    raw, rows = Counter(), Counter()
    higher = shared = 0
    cutoff = 9
    for shift in (840, 1282, 2310, 4004, 8190):
        window = range(shift // 12 + 1, shift - shift // 12)
        bs = [b for b in range(11, isqrt(shift) + 1) if prime(b) and shift % b]
        for n in window:
            for b in bs:
                if (shift - n) % b:
                    continue
                for a in divisors(n):
                    v = n // a
                    p = prime_power_base(v)
                    if not (cutoff < a <= 62 and min(prime_factors(a)) > 3 and v > cutoff and p):
                        continue
                    c = (shift - n) // b
                    key = (shift, a.bit_length(), b.bit_length(), p, b)
                    raw[key] += prefix(a, cutoff) * prefix(c, cutoff)
                    higher += v != p
                    shared += gcd(n, shift) > 1
        for a in range(cutoff + 1, 63):
            if min(prime_factors(a)) <= 3:
                continue
            for b in bs:
                for c in range(1, shift // b + 1):
                    n = shift - b*c
                    if n not in window or n % a:
                        continue
                    v = n // a
                    p = prime_power_base(v)
                    if v <= cutoff or p is None:
                        continue
                    key = (shift, a.bit_length(), b.bit_length(), p, b)
                    rows[key] += sum(mobius(i)*mobius(j)
                                     for i in divisors(a) if i <= cutoff
                                     for j in divisors(c) if j <= cutoff)
    assert raw == rows and higher and shared
    return len(raw), higher, shared


def lower_endpoint(b, u, upper):
    # Exact floor of a positive eighth root, using three integer square roots.
    power = 23**7 * 5**5 * 6**8 // (b**7 * u**5)
    moving = isqrt(isqrt(isqrt(power)))
    return min(upper, max(91 // b, moving, 2))


def compare_moving_windows():
    upper, limit = 11, 320
    checked = empty = varied = 0
    for u in (3, 5, 7, 11):
        for start in range(11, 42, 3):
            endpoints = [lower_endpoint(b, u, upper) for b in range(start, start+3)]
            lo, hi = min(endpoints), max(endpoints)
            varied += lo < hi
            empty += endpoints.count(upper)
            total_discrepancy = total_band = 0
            for c in range(1, limit + 1):
                sums = [sum(mobius(e) for e in divisors(c) if r < e <= upper)
                        for r in endpoints]
                assert sums == [prefix(c, upper) - prefix(c, r) for r in endpoints]
                band = sum(1 for e in divisors(c) if lo < e <= hi)
                discrepancy = max(abs(value - sums[0]) for value in sums)
                assert discrepancy <= band
                total_discrepancy += discrepancy
                total_band += band
                checked += 1
            assert total_discrepancy <= total_band == sum(limit // j for j in range(lo+1, hi+1))
            assert total_band <= sum((Fraction(limit, j) for j in range(lo+1, hi+1)), Fraction())
    assert varied and empty
    return checked, varied, empty


def split_small(v, z):
    w = v
    for p in prime_factors(v):
        if p <= z:
            while w % p == 0:
                w //= p
    return v // w, w


@cache
def ordered_triples(v):
    return sum(len(divisors(v // x)) for x in divisors(v))


def check_rough_rows():
    counts = Counter()
    for v in range(1, 1201):
        if any(3 < p <= 11 for p in prime_factors(v)):
            continue
        s, w = split_small(v, 3)
        assert gcd(s, w) == 1 and s*w == v and all(p > 11 for p in prime_factors(w))
        assert ordered_triples(v) == ordered_triples(s)*ordered_triples(w)
        counts['factorisations'] += 1
    for shift in (154, 420, 1282):
        for a in (5, 7, 11):
            for s in (1, 2, 3, 4, 6):
                r = a*s
                for c in range(1, 19):
                    if gcd(r, c) != 1:
                        continue
                    b0 = (shift*pow(c, -1, r)) % r
                    w0 = (shift-c*b0)//r
                    actual = {(b, (shift-c*b)//r) for b in range(11, 50)
                              if c*b < shift and (shift-c*b) % r == 0}
                    parametrised = {(b0+r*k, w0-c*k) for k in range(-1, 51)
                                    if 11 <= b0+r*k < 50 and w0-c*k > 0}
                    assert actual == parametrised
                    counts['lines'] += 1
                    for p in (3, 5, 7, 11, 13, 17):
                        if (2*shift*r*c) % p == 0:
                            continue
                        forbidden = [k for k in range(p) if (b0+r*k)*(w0-c*k) % p == 0]
                        assert len(forbidden) == 2
                        counts['prime roots'] += 1
    return counts


def check_marked_sign():
    marks = (5, 7, 11)
    tests = negative = 0
    for v in range(2, 1801):
        tags = [p for p in marks if v % p == 0]
        if not tags or any(v % (p*p) == 0 for p in tags):
            continue
        weights = [Fraction(1, 1+sum((v//p) % q == 0 for q in marks)) for p in tags]
        assert sum(weights) == 1
        assert sum(weight * -mobius(v//p) for weight, p in zip(weights, tags)) == mobius(v)
        tests += 1
        negative += mobius(v) < 0
    assert negative
    return tests, negative


def check_shared_shift():
    limit = 12
    congruences = shared_hits = prefixes = marked_cutoffs = 0
    for shift in (924, 1282, 2310, 4290):
        for a in range(limit+1, 52):
            for v in (13, 17, 19, 23, 29, 31):
                n = a*v
                if n >= shift:
                    continue
                for b in (17, 19, 23, 29, 31, 37, 41):
                    if shift % b == 0 or (shift-n) % b:
                        continue
                    reconstructed = 0
                    for e in range(1, limit+1):
                        if mobius(e) == 0:
                            continue
                        g = gcd(e, shift)
                        j = e//g
                        assert gcd(j, shift) == 1 and mobius(e) == mobius(g)*mobius(j)
                        hit = (shift-n) % (b*e) == 0
                        scaled = a % g == 0 and (shift//g - n//g) % (b*j) == 0
                        assert hit == scaled
                        congruences += 1
                        if scaled:
                            reconstructed += mobius(g)*mobius(j)
                            shared_hits += g > 1
                    assert reconstructed == prefix((shift-n)//b, limit)
        for h in divisors(shift):
            for c in range(h, 511, h):
                z = c
                for p in prime_factors(h):
                    while z % p == 0:
                        z //= p
                expected = sum(mobius(i)*prefix(z, limit//i)
                               for i in divisors(h) if mobius(i))
                assert prefix(c, limit) == expected
                prefixes += 1
    for r in (3, 5, 7, 11):
        for cofactor in range(1, 200):
            if cofactor % r:
                assert prefix(r*cofactor, limit) == prefix(cofactor, limit) - prefix(cofactor, limit//r)
                marked_cutoffs += 1
    assert shared_hits
    return congruences, shared_hits, prefixes, marked_cutoffs


def check_log_saving():
    upper_log_two = Fraction(347, 500)
    exponential_lower = sum(upper_log_two**j / factorial(j) for j in range(5))
    complement = 1 - upper_log_two
    remainder = complement**2/2 + complement**3/3 - 2*upper_log_two/25
    assert exponential_lower > 2 and remainder > 0
    return exponential_lower-2, remainder


if __name__ == '__main__':
    print('Leaf keys, higher-power rows, rows sharing a factor with the shift:', *compare_leaf())
    print('Moving prefixes, bins changing endpoint, empty endpoint cases:', *compare_moving_windows())
    print('Rough multiplicities, parametrised lines and local roots:', dict(check_rough_rows()))
    print('Marked Mobius slots and negative cases:', *check_marked_sign())
    print('Scaled congruences, shared-factor hits, multiple-prefix and cutoff identities:',
          *check_shared_shift())
    print('Rational margins certifying the 1/25 saving:', *check_log_saving())
