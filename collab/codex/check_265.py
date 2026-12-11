"""Exact finite checks for the two short divisors in note 265."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod

from check_254 import mobius, prime_factors
from check_256 import divisors
from check_258 import prefix


def check_colour_identity():
    primes = (2, 3, 5, 7)
    labels = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 18, 21, 25, 35)
    supports = {a: set(prime_factors(a)) for a in labels}
    red_sets = [
        {p for index, p in enumerate(primes) if mask & (1 << index)}
        for mask in range(1 << len(primes))
    ]
    counts = Counter()
    for j, d in product(labels, repeat=2):
        red, blue = supports[j], supports[d]
        eligible = sum(red <= selected and blue.isdisjoint(selected) for selected in red_sets)
        weight = 2**(len(red)+len(blue))
        assert Fraction(weight*eligible, len(red_sets)) == (gcd(j, d) == 1)
        counts["colour identities"] += 1
        counts["incompatible supports"] += not eligible
    return counts


def check_crt():
    counts = Counter()
    for v, other, delta in ((3, 7, 2), (5, 17, 4), (7, 19, 3), (5, 7, 1)):
        for j, k, t, d in product((1, 2, 4, 5, 6), (5, 7, 11), (11, 13, 17), (1, 2, 3, 6, 9)):
            q1, q2 = delta*j*k, delta*t*d
            if gcd(v, q1) != 1 or gcd(other, q2) != 1 or gcd(q1, q2) != delta:
                continue
            shift = 23
            left, right = shift*pow(v, -1, q1) % q1, shift*pow(other, -1, q2) % q2
            root = left+q1*((right-left)//delta*pow(j*k, -1, t*d) % (t*d))
            assert (v*root-shift) % q1 == (other*root-shift) % q2 == 0
            phase = Fraction(shift, delta*v*j*k*t*d)
            phase += Fraction(shift*((v-other)//delta)*pow(other*j*k, -1, v*t*d), v*t*d)
            assert (phase-Fraction(root, lcm(q1, q2))).denominator == 1
            counts["first Poisson phases"] += 1
            counts["nontrivial common modulus"] += delta > 1
    return counts


def check_cross_phases():
    counts = Counter()
    for k, t in product((3, 5, 7, 11), (5, 7, 11)):
        v, other, shift = 13, 17, -29
        terms = []
        for j, d, h in product((1, 2, 3, 4, 6), (1, 5, 7, 25, 35), (-2, -1, 1, 2)):
            if gcd(other*j*k, v*t*d) == 1:
                phase = Fraction(shift*h*pow(other*j*k, -1, v*t*d), v*t*d)
                terms.append((j, d, h, phase))
        for j, d, h, first in terms:
            for jp, dp, hp, second in terms:
                target = v*t*d*dp
                divisor = other*j*jp*k
                assert gcd(target, divisor) == 1
                diff = h*jp*dp-hp*j*d
                merged = Fraction(shift*diff*pow(divisor, -1, target), target)
                assert (first-second-merged).denominator == 1
                counts["second-square phases"] += 1
                counts["both inner pairs share primes"] += gcd(j, jp) > 1 and gcd(d, dp) > 1
                counts["same-side nonunits"] += gcd(j, k) > 1 or gcd(d, t) > 1
                counts["zero difference"] += not diff
    return counts


def check_difference_counts():
    # Multiple labels can represent the same X=jd. The individual supports
    # need not be restricted for the nonnegative majorant in (10).
    labels = tuple(product((3, 4, 6), (5, 6, 8, 10)))
    hs = (-3, -2, -1, 1, 2, 3)
    by_spectral_labels = Counter()
    by_product = Counter()
    for (j, d), (jp, dp) in product(labels, repeat=2):
        x, y = j*d, jp*dp
        for h, hp in product(hs, repeat=2):
            u = h*y-hp*x
            if u:
                by_spectral_labels[u, j*jp, d*dp] += 1
    for x, nx in Counter(j*d for j, d in labels).items():
        for y, ny in Counter(j*d for j, d in labels).items():
            for u in range(-3*(x+y), 3*(x+y)+1):
                if u:
                    solutions = sum((h*y-u) % x == 0 and (h*y-u)//x in hs for h in hs)
                    if solutions:
                        by_product[u, x*y] += nx*ny*solutions
    regrouped = Counter()
    for (u, r, s), count in by_spectral_labels.items():
        regrouped[u, r*s] += count
    assert by_product == regrouped
    for divisor in range(1, 38):
        fine = sum(n*n for (u, _, _), n in by_spectral_labels.items() if u % divisor == 0)
        coarse = sum(n*n for (u, _), n in by_product.items() if u % divisor == 0)
        assert fine <= coarse
    return {"nonzero differences with labels": sum(by_product.values()), "divisibility norms": 37}


def check_modulus_weights():
    counts = Counter()
    for root_prime in (False, True):
        whole = Counter()
        large_column = defaultdict(Counter)
        for r, m0, t, small in product((3, 5, 7), (1, 2, 3, 5, 6, 10), (17, 19, 23), range(1, 27)):
            if root_prime != (m0 == 1) or gcd(r, m0) != 1 or not mobius(small):
                continue
            b0, b = r*m0, r*m0*t
            cutoff = 22//r
            assert prefix(m0*t, cutoff) == prefix(m0, cutoff)
            weight = mobius(small)*(1 if root_prime else prefix(m0, cutoff))
            whole[b*small] += weight
            large_column[t][b0*small] += weight
            counts["model rows"] += 1
            counts["short divisor shares b"] += weight != 0 and gcd(small, b) > 1
        recovered = Counter()
        for t, column in large_column.items():
            for d, coefficient in column.items():
                recovered[t*d] += coefficient
        assert whole == recovered
        assert any(n < 0 for n in whole.values()) and any(n > 0 for n in whole.values())
    return counts


def check_margins():
    ranges = (
        (1742, 1754, Fraction(-123, 2000), Fraction(-351, 4000)),
        (1916, 1924, Fraction(-19, 1000), Fraction(-873, 4000)),
    )
    counts = Counter()
    for lo, hi, expected_diag, expected_off in ranges:
        worst_diag = worst_off = Fraction(-2)
        for pi, ri in product(range(251), range(lo, hi+1)):
            p, r = Fraction(pi, 4000), Fraction(ri, 4000)
            w = Fraction(1, 2)+p
            s, h, theta = w-r, 2*w-1, Fraction(7, 32)
            diag = (w-p)+r+h+p+s-(p+3*w-r)
            off = 2*(h+p+s)+3*p+2*r+5*s+theta-2*(p+3*w-r)
            assert diag == r-Fraction(1, 2)
            assert off == theta+8*w-Fraction(7, 2)-3*r
            worst_diag, worst_off = max(worst_diag, diag), max(worst_off, off)
            counts["rational exponent boxes"] += 1
        assert (worst_diag, worst_off) == (expected_diag, expected_off)
    return counts


def check_quarter_reduction():
    # These integer thresholds preserve the strict inequalities used for (13).
    counts = Counter()
    for b in range(4001, 6001):
        factors = prime_factors(b)
        if not mobius(b) or factors[-1] > 149:
            continue
        small = prod(p for p in factors if p <= 19)
        if small >= 6:
            block = 1
            for p in factors:
                block *= p
                if block >= 6:
                    break
            remaining = b//block
            assert block//p < 6 <= block and p <= 19 and p < prime_factors(remaining)[0]
            for cutoff in (8, 12, 17):
                expanded = sum(mobius(i)*mobius(j) for i in divisors(block)
                               for j in divisors(remaining) if i*j <= cutoff)
                assert expanded == prefix(b, cutoff)
            counts["ordered prefix rows"] += 1
            continue
        large = [p for p in factors if p > 19]
        assert len(large) == 2
        s, t = large
        for cutoff in (8, 12, 17):
            assert small <= cutoff < s
            assert prefix(b, cutoff) == (small == 1)
        counts["zero by complete divisor sum"] += small > 1
        if small == 1:
            if s <= 53:
                counts["smaller-prime rows"] += 1
            else:
                assert 53 < s < t < Fraction(6000, 53)
                counts["retained prime pairs"] += 1
    assert all(counts[key] for key in ("ordered prefix rows", "zero by complete divisor sum",
                                      "smaller-prime rows", "retained prime pairs"))
    return counts


if __name__ == "__main__":
    for check in (check_colour_identity, check_crt, check_cross_phases,
                  check_difference_counts, check_modulus_weights, check_margins, check_quarter_reduction):
        print(dict(check()))
