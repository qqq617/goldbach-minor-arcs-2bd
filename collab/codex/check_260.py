"""Exact finite checks for the two arithmetic reductions in note 260."""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, lcm, prod

from check_254 import mobius, phi, prime_factors
from check_256 import divisors
from check_258 import prefix, prime


@cache
def tags(n):
    # In the scaled models these are the marked primes.
    return sum(p <= 13 for p in prime_factors(n))


def check_residual_rows():
    counts = Counter()
    # The logarithms of v and b are common to all four terms on an integer row.
    for shift, level in ((6006, 120), (7560, 145), (10010, 165), (15120, 210)):
        cutoff, largest = 5, Fraction(shift, level)
        for n in range(shift // 4 + 1, 3*shift // 4):
            aa = [a for a in divisors(n) if cutoff < a <= 40 and tags(a)]
            for b in divisors(shift-n):
                if not (isqrt(shift)//2 < b <= isqrt(shift) and shift % b):
                    continue
                if min(prime_factors(b)) <= 3:
                    continue
                c = (shift-n)//b
                if not tags(c):
                    continue
                for a in aa:
                    v = n//a
                    if min(prime_factors(v)) <= 3:
                        continue
                    dl, dr = level//a, level//c
                    assert 0 < dl < min(largest, v) and 0 < dr < min(largest, b)
                    ml, mr = prefix(v, dl), prefix(b, dr)
                    pv, pb = int(prime(v)), int(prime(b))
                    original = prefix(a, cutoff)*prefix(c, cutoff)
                    residual = original*(pv-ml)*(pb-mr)
                    assert original*(pv*pb - (ml*pb + pv*mr - ml*mr)) == residual
                    counts["rows"] += 1
                    counts["shared"] += gcd(a, c) > 1
                    counts["two_tags_each"] += min(tags(a), tags(c)) >= 2
                    if residual:
                        assert not prime(v) and not prime(b)
                        assert max(prime_factors(n) + prime_factors(shift-n)) <= largest
                        assert residual == original*ml*mr
                        counts["positive" if residual > 0 else "negative"] += 1
                    if max(prime_factors(v)) > largest:
                        assert pv == ml
                    if max(prime_factors(b)) > largest:
                        assert pb == mr
    assert all(counts[name] for name in ("shared", "two_tags_each", "positive", "negative"))
    return counts


def check_unit_centres():
    counts = Counter()
    for shift in (420, 462, 630, 840):
        for w in (4, 7, 11, 18):
            for sigma in (1, 2, 3, 5, 6, 10, 15):
                bound = 45
                g0 = gcd(w*sigma, shift)
                w0, a0 = w*sigma//g0, shift//g0
                for n in range(2, shift, 11):
                    direct = Fraction()
                    regrouped = Fraction()
                    for j in range(1, bound+1):
                        if not mobius(j):
                            continue
                        q = w*lcm(j, sigma)
                        g = gcd(q, shift)
                        assert (n-shift) % q != 0 or n % g == 0
                        if n % g or gcd(n//g, q//g) != 1:
                            continue
                        direct += Fraction(mobius(j)*mobius(sigma), phi(q//g))
                        counts["nonunit"] += g > 1
                        counts["overlap"] += gcd(j, sigma) > 1
                        counts["true_hits"] += (n-shift) % q == 0
                    for d in divisors(sigma):
                        for h in divisors(a0):
                            g = g0*h
                            if not mobius(h) or n % g or gcd(h, sigma) != 1:
                                continue
                            if gcd(w0, n//g) != 1:
                                continue
                            excluded = sigma*a0*(n//g)
                            factor = mobius(sigma)*mobius(d)*mobius(h)
                            for e in range(1, bound//(d*h)+1):
                                if mobius(e) and gcd(e, excluded) == 1:
                                    regrouped += Fraction(factor*mobius(e), phi(w0*e))
                                    counts["repeated_modulus_prime"] += gcd(w0, e) > 1
                    assert direct == regrouped, (shift, w, sigma, n)
                    counts["centres"] += 1
    assert all(counts[name] for name in
               ("nonunit", "overlap", "true_hits", "repeated_modulus_prime"))
    return counts


def check_presieve_and_moments():
    presieves = specified_multiples = balanced = 0
    for n in range(1, 1001):
        primes = prime_factors(n)
        for z in (2, 3, 5, 11):
            small = [p for p in primes if p <= z]
            for k in (0, 1, 2, 4):
                test = sum(mobius(d) for d in divisors(n)
                           if len(prime_factors(d)) <= k and
                           all(p <= z for p in prime_factors(d)))
                if len(small) <= k:
                    assert test == int(not small)
                    presieves += 1
        for h in divisors(n):
            core = n
            for p in prime_factors(h):
                while core % p == 0:
                    core //= p
            rad_h = prod(prime_factors(h))
            for cutoff in (3, 11, 32):
                terms = [mobius(i)*prefix(core, cutoff//i) for i in divisors(rad_h)]
                assert prefix(n, cutoff) == sum(terms)
                assert sum(terms)**2 <= len(terms)*sum(x*x for x in terms)
                specified_multiples += 1
        if primes and max(primes)**3 <= n*n:
            assert any(n <= d**3 <= n*n for d in divisors(n))
            balanced += 1
    return presieves, specified_multiples, balanced


def check_exponents():
    # Positive atanh series bounds for log(x) at the rational x used here.
    def log_interval(x):
        t = (x-1)/(x+1)
        lower = 2*sum(t**(2*j+1)/(2*j+1) for j in range(12))
        return lower, lower + 2*t**25/(25*(1-t*t))

    beta, kappa, r = Fraction(1, 60), Fraction(1, 2000), Fraction(1, 16)
    lam = Fraction(11, 4)
    e = 2*(r+2*kappa*(1-r))
    log2_low, log2_high = log_interval(Fraction(2))
    assert 1-beta-2*e-log2_high > Fraction(1, 100)
    assert lam*log_interval(lam)[0]-lam-beta > Fraction(1, 100)
    # Machin's identity and two alternating bounds for arctan.
    pi_low = 16*(Fraction(1, 5)-Fraction(1, 3*5**3))-4*Fraction(1, 239)
    assert pi_low > Fraction(314, 100)
    d0_low = (1-(1-log_interval(1/log2_high)[0])/log2_low)/2
    assert d0_low > Fraction(17, 400)
    assert 1-beta-3/pi_low > Fraction(1, 50)
    assert d0_low-beta-1/(16*pi_low) > Fraction(1, 200)
    theta, short = Fraction(51, 100)+Fraction(1, 500), Fraction(1, 1000)
    assert 33*theta+36*short < 17 and 15*theta+15*short < 8


if __name__ == "__main__":
    print("Integer rows:", dict(check_residual_rows()))
    print("Unit centres:", dict(check_unit_centres()))
    print("Presieves, multiple-conditioned cutoffs, balanced products:",
          check_presieve_and_moments())
    check_exponents()
    print("Both prime-count tails, both frequency bounds and dispersion margins verified.")
