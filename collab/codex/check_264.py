"""Check the fixed-index reduction for two distinct large endpoint primes."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, gcd, lcm

from check_254 import mobius
from check_255 import divisors


def check_phases():
    counts = Counter()
    for v1, v2 in ((2, 3), (3, 5), (5, 2)):
        for d, other, z in product((7, 11, 13), (7, 11, 13), (1, 4, 7, 11, 14)):
            c = v1*z*d*other
            for k in (1, 2, 5, 7, 17):
                if gcd(v2*k, c) != 1:
                    continue
                unit = pow(v2*k, -1, c)
                for h, h2 in product((-2, -1, 1, 2), repeat=2):
                    diff = h*other-h2*d
                    original = (Fraction(h*pow(v2*k, -1, v1*z*d), v1*z*d)
                                - Fraction(h2*pow(v2*k, -1, v1*z*other), v1*z*other))
                    assert (original-Fraction(diff*unit, c)).denominator == 1
                    if d != other:
                        assert gcd(diff, d*other) == 1
                    else:
                        reduced = Fraction((h-h2)*pow(v2*k, -1, v1*z*d), v1*z*d)
                        assert (reduced-original).denominator == 1
                    counts["rational phases"] += 1
                    counts["outer factor shares large prime"] += gcd(z, d*other) > 1
                    counts["same prime, nonzero difference"] += d == other and h != h2
    return counts


def polynomial_division(a, b):
    """Quotient and remainder over the integers, for a monic divisor."""
    a = list(a)
    quotient = [0]*max(0, len(a)-len(b)+1)
    for shift in reversed(range(len(quotient))):
        coeff = a[shift+len(b)-1]
        quotient[shift] = coeff
        if coeff:
            for i, value in enumerate(b):
                a[shift+i] -= coeff*value
    return tuple(quotient), a[:len(b)-1]


@cache
def cyclotomic(n):
    polynomial = (-1,) + (0,)*(n-1) + (1,)
    for divisor in divisors(n):
        if divisor != n:
            polynomial, remainder = polynomial_division(polynomial, cyclotomic(divisor))
            assert not any(remainder)
    return polynomial


@cache
def kloosterman_counts(m, n, c):
    """Coefficients of the Kloosterman sum as a polynomial in a primitive root."""
    return Counter((m*x+n*pow(x, -1, c)) % c for x in range(c) if gcd(x, c) == 1)


def add_kloosterman(polynomial, c, m, n, weight):
    scale = len(polynomial)//c
    for exponent, count in kloosterman_counts(m % c, n % c, c).items():
        polynomial[scale*exponent] += weight*count


def check_lowering():
    counts = Counter()
    for c, twist, a in product((12, 18, 24, 30, 36, 45, 60, 72, 84), (2, 5, 7), (11, 15, 22, 36, 55)):
        if gcd(c*a, twist) != 1:
            continue
        levels = [b for b in divisors(c) if gcd(a, b) == 1]
        for m, u, sign in product((1, 2, 3, 6, 10, 12), (1, 2, 3, 5, 6, 10), (-1, 1)):
            # Check the full weighted identity in Z[X]/Phi_c(X), including
            # the unit from the short prime and every modulus-lowering term.
            diff = [0]*c
            add_kloosterman(diff, c, m, sign*a*u*pow(twist, -1, c), 1)
            for d in divisors(gcd(m, a*u, c)):
                da = gcd(d, a)
                d0 = d//da
                assert u % d0 == 0
                combined = (m//d)*(u//d0)
                for v in divisors(gcd(a//da, combined, c//d)):
                    mu = mobius(v)
                    if not mu:
                        continue
                    cp = c//(d*v)
                    ap, j = a//(da*v), combined//v
                    unit = pow(twist, -1, cp)
                    add_kloosterman(diff, cp, ap, sign*j*unit, -mu*d*v)
                    assert Fraction(ap*j, cp*cp) == Fraction(a*m*u, c*c)
                    for b in levels:
                        kappa = gcd(b, d*v)
                        assert kappa == gcd(b, d0)
                        assert cp % (b//kappa) == 0 and gcd(ap, twist*(b//kappa)) == 1
                    counts["nontrivial lowered terms"] += d*v > 1
                    counts["nontrivial inversion terms"] += v > 1
            _, remainder = polynomial_division(diff, cyclotomic(c))
            assert not any(remainder), (c, twist, a, m, u, sign)
            counts["exact Kloosterman identities"] += 1
    return counts


def check_difference_norms():
    counts = Counter()
    for d, other in ((11, 13), (23, 29), (41, 43), (47, 53)):
        for height in (1, 3, (d-1)//2):
            signed = range(-height, height+1)
            multiplicities = Counter(h*other-h2*d for h, h2 in product(signed, repeat=2) if h and h2)
            assert 0 not in multiplicities
            assert max(multiplicities.values()) == 1
            scale = 1
            while scale <= height*(d+other):
                for sign in (-1, 1):
                    mass = sum(value**2 for u, value in multiplicities.items() if scale <= sign*u < 2*scale)
                    # For fixed h, the admissible h' form at most one interval of step d.
                    assert mass <= min(scale, 2*height*(1+scale//d))
                    counts["dyadic difference norms"] += 1
                scale *= 2
            counts["distinct signed differences"] += len(multiplicities)
    return counts


def check_tagged_rows():
    counts = Counter()
    marks = (2, 3, 5)
    cutoff = 12
    for a, c, (p, q), (r, s, t) in product(
        (10, 14, 21, 22, 30, 33, 35, 39, 42, 55),
        range(14, 94),
        ((17, 19), (19, 23)),
        ((7, 11, 13), (7, 13, 17)),
    ):
        n, b = a*p*q, r*s*t
        shift = n+b*c
        if shift % 2 or gcd(b*p*q, shift) != 1:
            continue
        available = [v for v in marks if shift % v]
        left_tags = [v for v in available if a % v == 0]
        right_tags = [v for v in available if c % v == 0]
        if not left_tags or any(a % (v*v) == 0 for v in left_tags):
            continue

        def allowed(k):
            return 1 <= k and 2 <= k+len(left_tags) <= 3

        left = sum(mobius(i) for i in divisors(a) if i <= cutoff)
        right = sum(mobius(e) for e in divisors(c) if e <= cutoff)
        marked_left = sum(
            Fraction(sum(mobius(i) for i in divisors(a//v) if i <= cutoff < i*v), len(left_tags))
            for v in left_tags
        )
        assert left == marked_left
        reconstructed = 0
        for mask in range(1 << len(available)):
            sigma = 1
            for index, tag in enumerate(available):
                if mask & (1 << index):
                    sigma *= tag
            k = mask.bit_count()
            tag_coeff = sum((-1)**(k-j)*comb(k, j)*allowed(j) for j in range(k+1))
            for e in range(1, cutoff+1):
                if not mobius(e):
                    continue
                i0, g = gcd(e, sigma), gcd(e, shift)
                l = e//(i0*g)
                assert b*lcm(e, sigma) == g*b*sigma*l
                holds = n % g == 0 and (n//g-shift//g) % (b*sigma*l) == 0
                assert holds == (c % e == 0 and c % sigma == 0)
                if holds and tag_coeff:
                    reconstructed += tag_coeff*mobius(i0)*mobius(g)*mobius(l)
                    counts["nonunit divisor contributions"] += g > 1
                    counts["divisor contributions sharing b"] += gcd(l, b) > 1
        assert reconstructed == right*allowed(len(right_tags))
        assert marked_left*reconstructed == left*right*allowed(len(right_tags))
        counts["scaled even-shift rows"] += 1
    assert counts["nonunit divisor contributions"] and counts["divisor contributions sharing b"]
    return counts


def check_exponents():
    worst = [Fraction(-1)]*5
    for wi, si in product(range(2000, 2251), range(916, 925)):
        w, s = Fraction(wi, 4000), Fraction(si, 4000)
        h = 2*w-1
        fixed = max(Fraction(), Fraction(1, 4)-s)
        common = w+5*s/2+fixed+h/2-(2*w+s)
        e1 = common+h
        e2 = common+h/2+7*s/64
        assert e1 == 2*w+s/2-Fraction(5, 4)
        assert e2 == w+39*s/64-Fraction(3, 4)
        exponents = (e1, e2, h-s, 2*h-s-w/2, 2*h-w-s)
        worst = [max(old, new) for old, new in zip(worst, exponents)]
    assert worst[:2] == [Fraction(-19, 2000), Fraction(-2991, 64000)]
    assert all(value < 0 for value in worst)
    return tuple(map(str, worst))


if __name__ == "__main__":
    for check in (check_phases, check_lowering, check_difference_norms, check_tagged_rows):
        print(dict(check()))
    print("Maximum relative exponents:", check_exponents())
