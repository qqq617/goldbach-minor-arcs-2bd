"""Integer and rational checks for the switched semiprime sum in note 262."""

from collections import Counter
from fractions import Fraction as F
from math import factorial, gcd, isqrt, lcm

from check_254 import mobius, phi, prime_factors
from check_256 import divisors
from check_258 import prefix, prime
from check_261 import small_part


def check_cutoffs():
    counts = Counter()
    for number in range(2, 1801):
        for cutoff in (3, 6, 11, 19):
            factors = prime_factors(number)
            if number > cutoff and factors[0] > 2:
                composite = not prime(number)
                survives = factors[-1] <= cutoff or number // factors[-1] > cutoff
                model = prefix(number, cutoff)
                residual = int(composite and survives) * model
                assert model - residual == int(prime(number))
                counts["prime identity"] += 1
                if composite and model:
                    counts["nonzero composite"] += 1
                    if model < 0:
                        counts["negative prefix"] += 1
                if composite and number // factors[-1] == cutoff:
                    counts["cofactor at cutoff"] += 1
            u = small_part(number, 5)
            if u > 1:
                actual = sum(mobius(j)*mobius(e) for j in divisors(u)
                             for e in divisors(number//u)
                             if e*u > cutoff and e*j <= cutoff)
                assert actual == prefix(number, cutoff)
                counts["cofactor difference"] += 1
    assert counts["negative prefix"] and counts["cofactor at cutoff"]
    return counts


def check_lines():
    counts = Counter()
    # Build an actual row before testing every allowed sieve prime on its line.
    for a in (6, 8, 12, 15, 18, 22, 35, 44):
        for c in (5, 6, 9, 18, 24, 35):
            for r in (3, 5, 7):
                v, w = 11*13, 17
                shift = a*v+c*r*w
                if shift % 2 or shift % r == 0:
                    continue
                h = gcd(a, c)
                assert gcd(a, c*r) == h and shift % h == 0
                for ell in (3, 5, 7, 11, 13, 17, 19, 23):
                    if (2*shift*a*c*r) % ell == 0:
                        continue
                    parameters = range(ell)
                    w_roots = {j for j in parameters if (w+(a//h)*j) % ell == 0}
                    v_roots = {j for j in parameters if (v-(c*r//h)*j) % ell == 0}
                    assert len(w_roots) == len(v_roots) == 1 and w_roots.isdisjoint(v_roots)
                    counts["two distinct roots"] += 1
                    counts["nonunit line"] += h > 1
    assert counts["nonunit line"]
    return counts


def check_centres():
    counts = Counter()
    for shift in (60, 72, 130, 196, 270, 420, 630):
        for n in range(2, shift, 7):
            for rc in (6, 10, 21, 25, 36, 49):
                for sigma in (1, 2, 3, 6, 10):
                    cutoff = 25
                    max_g = 24
                    direct = F()
                    for f in range(1, cutoff+1):
                        modulus = rc*lcm(f, sigma)
                        g = gcd(shift, modulus)
                        if g <= max_g and n % g == 0 and gcd(n//g, modulus//g) == 1:
                            direct += F(mobius(f), phi(modulus//g))
                    q0 = rc*sigma
                    g0 = gcd(q0, shift)
                    q_unit, shift_unit = q0//g0, shift//g0
                    grouped = F()
                    for common in divisors(sigma):
                        for d in divisors(shift_unit):
                            g = g0*d
                            if not mobius(d) or gcd(d, sigma) > 1 or g > max_g or n % g:
                                continue
                            reduced_n = n//g
                            if gcd(reduced_n, q_unit) > 1:
                                continue
                            for ell in range(1, cutoff//(common*d)+1):
                                if gcd(ell, sigma*shift_unit*reduced_n) == 1:
                                    grouped += F(mobius(common)*mobius(d)*mobius(ell), phi(q_unit*ell))
                                    if mobius(ell) and gcd(q_unit, ell) > 1:
                                        counts["overlapping unit factors"] += 1
                    assert direct == grouped, (shift, n, rc, sigma, direct, grouped)
                    counts["rational centres"] += 1
    assert counts["overlapping unit factors"]
    return counts


def check_phases():
    counts = Counter()
    v1, v2, multiplier = 3, 5, -14
    for t in (7*7, 7*11, 11*13):
        for d in (1, 2, 7, 11, 14):
            for other in (2, 7, 14, 22):
                modulus = v1*t*d*other
                for k in range(1, 26):
                    denominator = v2*k
                    if gcd(denominator, modulus) != 1:
                        continue
                    for h, h2 in ((1, 1), (-1, 2), (2, -3), (d, other)):
                        first_mod, second_mod = v1*t*d, v1*t*other
                        first = F(multiplier*h*pow(denominator, -1, first_mod), first_mod)
                        second = F(multiplier*h2*pow(denominator, -1, second_mod), second_mod)
                        numerator = multiplier*(h*other-h2*d)
                        combined = F(numerator*pow(denominator, -1, modulus), modulus)
                        assert (first-second-combined).denominator == 1
                        counts["combined phases"] += 1
                        counts["shared rough modulus"] += gcd(t, d*other) > 1
    assert counts["shared rough modulus"]
    return counts


def check_margins():
    total = F(1, 2) + F(21, 1000) + F(1, 32)
    upper = F(7, 16)
    assert upper+total == F("0.98975")
    assert 2*total-(upper-F(1, 1000))/4 == F("0.995375")
    assert F(481, 1000)-F(1, 32) == F(1799, 4000) < F(9, 20)
    for eps in (F(1, 1000), F(1, 2000), F(1, 100000)):
        eta = F(7, 128)-eps
        total = F(1, 2)+eta
        assert upper+total == F(127, 128)-eps < 1
        assert 2*total-(upper-eps)/4 == 1-7*eps/4 < 1
        assert F(1, 2)-eta == F(57, 128)+eps
        assert eta-F(21, 1000) > F(3, 100)
    # log(2) < t from Taylor's positive terms, then -log(t) from below.
    t = F(347, 500)
    assert sum(t**j/factorial(j) for j in range(5)) > 2
    lower = sum((1-t)**j/j for j in range(2, 7))/t
    assert lower > F(1, 12) and lower-F(1, 60)-F(1, 16) > F(1, 200)


def check_real_rows():
    counts = Counter()
    # Both original logarithms remain symbolic by using (p*q, r*w) as keys.
    for shift in (12000, 18018, 27720, 45046, 48796, 60060, 64980):
        prime_sum, model, remainder = Counter(), Counter(), Counter()
        moving_model, moving_remainder = Counter(), Counter()
        for a in range(16, 50):
            if not set(prime_factors(a)).intersection((2, 3, 5)):
                continue
            for p in (7, 11, 13, 17):
                for q in (7, 11, 13, 17):
                    if q < p:
                        continue
                    other_side = shift-a*p*q
                    if not shift//20 < other_side < shift-shift//20:
                        continue
                    for r in (3, 5, 7):
                        if other_side % r or shift % r == 0:
                            continue
                        for w in divisors(other_side//r):
                            if not 8 < w <= 135 or min(prime_factors(w)) <= 2:
                                continue
                            if not isqrt(shift)//3 < r*w <= isqrt(shift):
                                continue
                            c = other_side//(r*w)
                            if not set(prime_factors(c)).intersection((2, 3, 5)):
                                continue
                            key = p*q, r*w
                            weight = prefix(a, 15)*prefix(c, 15)
                            prime_sum[key] += int(prime(w))*weight
                            model[key] += prefix(w, 8)*weight
                            largest = max(prime_factors(w))
                            if not prime(w) and (largest <= 8 or 9*largest <= 135):
                                remainder[key] += prefix(w, 8)*weight
                            moving_cut = 24//r
                            moving_model[key] += prefix(w, moving_cut)*weight
                            if not prime(w) and 24*largest < isqrt(shift):
                                moving_remainder[key] += prefix(w, moving_cut)*weight
                            counts["integer rows"] += 1
                            counts["positive true weight"] += prime(w) and weight > 0
                            counts["negative true weight"] += prime(w) and weight < 0
        for key in prime_sum.keys() | model.keys() | remainder.keys():
            assert prime_sum[key] == model[key] - remainder[key]
            assert prime_sum[key] == moving_model[key] - moving_remainder[key]
    assert counts["positive true weight"] and counts["negative true weight"]
    return counts


if __name__ == "__main__":
    check_margins()
    for check in (check_cutoffs, check_lines, check_centres, check_phases, check_real_rows):
        print(dict(check()))
