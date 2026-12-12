"""Exact finite checks for the rough-cofactor dispersion in note 267."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, lcm

from check_254 import mobius, prime_factors
from check_256 import divisors
from check_258 import prefix, prime


def check_modulus_groupings():
    counts = Counter()
    shift = 102
    divisors_e = (1, 5, 7, 11, 13, 35)
    for b1, b2, e1, e2 in product((37, 41), (43, 47), divisors_e, divisors_e):
        q1, q2 = b1*e1, b2*e2
        delta = gcd(q1, q2)
        for p, other in product((5, 7, 11, 13, 19, 23, 29, 31), repeat=2):
            if p == other or (p-other) % delta or gcd(p, q1)*gcd(other, q2) != 1:
                continue
            f = (p-other)//delta
            left, right = shift*pow(p, -1, q1) % q1, shift*pow(other, -1, q2) % q2
            root = left+q1*((right-left)//delta*pow(q1//delta, -1, q2//delta) % (q2//delta))
            assert root % q1 == left and root % q2 == right
            for j, k in ((e1//delta, b1), (1, q1//delta)):
                t, d = b2, e2//delta
                phase = Fraction(shift, delta*p*j*k*t*d)
                phase += Fraction(shift*f*pow(other*j*k, -1, p*t*d), p*t*d)
                assert (phase-Fraction(root, lcm(q1, q2))).denominator == 1
                counts["CRT phases across both groupings"] += 1
            counts["CRT pairs with common modulus"] += delta > 1
    return counts


def supported_part(n, prime_support):
    part = 1
    for p in prime_support:
        while n % p == 0:
            part *= p
            n //= p
    return part


def check_collisions():
    counts = Counter()
    height = 4
    freqs = [h for h in range(-height, height+1) if h]
    conductors = (1, 2, 4, 5, 8, 10, 16, 20, 25, 50, 100, 125)
    for delta, outer in product((1, 3), (False, True)):
        labels = []
        for p, other, j, d in product((7, 13), (11, 17, 19), (1,) if outer else (1, 3, 11), (1, 7, 13)):
            if (p-other) % delta:
                continue
            f = (p-other)//delta
            r, s = other*j, p*d
            assert gcd(r, s) == gcd(r*s, 10) == 1
            labels.append((r, s, f, Fraction(f, r*s)))
        combined, factorizations = Counter(), Counter()
        energies_by_label = defaultdict(Counter)
        for (r, s, f, slope), (r2, s2, f2, slope2) in product(labels, repeat=2):
            entry = r*r2, s*s2
            factorizations[entry] += 1
            c1, c2 = f*r2*s2, f2*r*s
            g = gcd(c1, c2)
            rel = Fraction(g, max(abs(c1), abs(c2)))
            den, den2 = slope.denominator, slope2.denominator
            assert rel == Fraction(gcd(slope.numerator, slope2.numerator)*gcd(den, den2),
                                   max(abs(slope.numerator)*den2, abs(slope2.numerator)*den))
            assert rel <= Fraction(gcd(den, den2), max(den, den2))
            hits = Counter(c1*h-c2*k for h, k in product(freqs, repeat=2))
            assert max(hits.values()) <= 1+2*height*rel
            counts["fixed-label collision maxima"] += 1
            counts["labels with reduced denominator"] += den != r*s or den2 != r2*s2
            for u, n in hits.items():
                if u:
                    combined[u, entry] += (-1)**((r+s+f2) % 2)*n
            for nu in conductors:
                assert gcd(c1, nu) <= supported_part(abs(f), (2, 5))
                total = sum(n for u, n in hits.items() if u % nu == 0)
                assert total <= 2*height*(1+Fraction(2*height*gcd(c1, nu), nu))
                energies_by_label[nu][entry] += sum(n*n for u, n in hits.items() if u and u % nu == 0)
                counts["congruence counts"] += 1
        for nu in conductors:
            norm = sum(n*n for (u, _), n in combined.items() if u % nu == 0)
            assert norm <= sum(factorizations[key]*val for key, val in energies_by_label[nu].items())
            counts["grouped conductor norms"] += 1
    return counts


def dyadic_lower(n):
    return 1 << (n.bit_length()-1)


def check_original_prefixes():
    counts = Counter()
    small_limit, cutoff, next_limit = 5, 13, 17
    for shift in (16384, 32770, 60006):
        for a in range(cutoff+1, 245):
            primes_a = prime_factors(a)
            if min(primes_a) <= small_limit or gcd(a, shift) != 1:
                continue
            if any(cutoff < p <= next_limit for p in primes_a):
                continue
            short = [p for p in primes_a if p <= cutoff]
            weight = 1-len(short)
            assert prefix(a, cutoff) == weight
            if not weight:
                continue
            for b in range(19, isqrt(shift)+1):
                if not prime(b) or gcd(b, shift*a) != 1:
                    continue
                scale = dyadic_lower(b)
                if short:
                    short_scale = dyadic_lower(max(short))
                    chosen = [p for p in short if dyadic_lower(p) == short_scale]
                    assert sum(Fraction(1, len(chosen)) for _ in chosen) == 1
                    end = min(cutoff, shift*short_scale//(4*scale*scale*4))
                else:
                    end = min(cutoff, isqrt(shift)//(2*scale*4))
                for v in range(shift*pow(a, -1, b) % b, shift//a+1, b):
                    if v <= cutoff or not prime(v) or gcd(v, shift) != 1:
                        continue
                    c = (shift-a*v)//b
                    if c < 1:
                        continue
                    tail = sum(mobius(e) for e in divisors(c) if end < e <= cutoff)
                    assert weight*prefix(c, cutoff) == weight*(prefix(c, end)+tail)
                    counts["true rows with moving prefixes"] += 1
                    if tail:
                        counts["nonzero tails on negative left weights" if short
                               else "nonzero tails on positive left weights"] += 1
    assert counts["nonzero tails on negative left weights"]
    assert counts["nonzero tails on positive left weights"]
    return counts


if __name__ == "__main__":
    result = check_modulus_groupings() + check_collisions() + check_original_prefixes()
    for name, value in result.items():
        print(f"{name}: {value:,}")
