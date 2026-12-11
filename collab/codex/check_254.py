"""Finite identities and exponent checks for note 254. Run with Python 3."""

from cmath import exp, pi
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, prod, sqrt


@cache
def prime_factors(n):
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            factors.append(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return tuple(factors)


@cache
def mobius(n):
    factors = prime_factors(n)
    return (-1) ** len(factors) if prod(factors) == n else 0


@cache
def units(q):
    return tuple(x for x in range(q) if gcd(x, q) == 1)


@cache
def root(q, residue):
    return exp(2j * pi * residue / q)


@cache
def kloosterman_residues(m, n, q):
    return sum(root(q, (m*x + n*pow(x, -1, q)) % q) for x in units(q))


def kloosterman(m, n, q):
    return kloosterman_residues(m % q, n % q, q)


def close(actual, expected):
    assert abs(actual-expected) < 1e-8 * max(1, abs(expected)), (actual, expected)


def spectrum(q, values):
    return [
        sum(weight * root(q, -m*x % q) for x, weight in values) / q
        for m in range(q)
    ]


def check_centred_rectangles():
    axes = 0
    rectangles = 0
    for q in (6, 10, 15, 21, 30):
        phi = len(units(q))
        ramanujan = [kloosterman(m, 0, q) for m in range(q)]
        for c in units(q):
            def centred(m, n):
                return kloosterman(m, c*n, q) - ramanujan[m]*ramanujan[n]/phi

            for m in range(q):
                close(centred(0, m), 0)
                close(centred(m, 0), 0)
                axes += 2
            for offset in (0, 3):
                xs = [(x, (x+offset) % 5-2) for x in range(-2, q+4)]
                ys = [(y, (2*y+1) % 7-3) for y in range(2+offset, 2*q+2)]
                f, h = spectrum(q, xs), spectrum(q, ys)
                physical = sum(wx*wy * (
                    int(x*y % q == c) - Fraction(int(gcd(x*y, q) == 1), phi)
                ) for x, wx in xs for y, wy in ys)
                dual = sum(f[m]*h[n]*centred(m, n)
                           for m in range(1, q) for n in range(1, q))
                close(dual, float(physical))
                rectangles += 1
    return rectangles, axes


def check_complete_correlation():
    count = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        for u, v in product(units(p), repeat=2):
            traces = [
                kloosterman(1, u*z, p) * kloosterman(1, v*z, p).conjugate() / p
                for z in range(p)
            ]
            for j in range(p):
                actual = sum(value * root(p, j*z % p) for z, value in enumerate(traces))
                if j == 0:
                    expected = p-1 if u == v else -1
                else:
                    inv = pow(j, -1, p)
                    expected = root(p, -(u+v)*inv % p) * kloosterman(inv, u*v*inv, p) - 1
                close(actual, expected)
                count += 1
    return count


def check_factorisation():
    count = shared = 0
    for b, e in ((7, 6), (11, 10), (17, 15)):
        q = b*e
        scalar = q-1
        cache_by_class = {}
        for g in units(q):
            if g > 3*e:
                break
            c = scalar * pow(g, -1, q) % q
            for m, n in product(range(-8, 9), repeat=2):
                if (m*n) % b == 0:
                    continue
                dm, dn = gcd(m, e), gcd(n, e)
                sign = 1 if m*n > 0 else -1
                length = abs(m*n) // (dm*dn)
                small_part = 1
                for p in prime_factors(e):
                    if dm % p == 0 and dn % p == 0:
                        small_part *= p-1
                    elif dm % p == 0 or dn % p == 0:
                        small_part *= -1
                    else:
                        arg = c * sign*dm*dn*length * pow(q//p, -1, p)**2
                        small_part *= kloosterman(1, arg, p)
                key = (g % e, dm, dn, sign, length % e)
                close(small_part, cache_by_class.setdefault(key, small_part))
                bound = 2**len(prime_factors(e)) * sqrt(e*gcd(dm, dn))
                assert abs(small_part) <= bound + 1e-8
                slope = scalar*sign*dm*dn*pow(e, -1, b)**2 * pow(g, -1, b)
                close(kloosterman(m, c*n, q), small_part*kloosterman(1, slope*length, b))
                shared += gcd(dm, dn) > 1
                count += 1
        # These residues wrap modulo b inside a group of g of length below q.
        for residue in range(e):
            gs = [g for g in range(1, q) if g % e == residue and gcd(g, q) == 1]
            assert len({pow(g, -1, b) for g in gs}) == len(gs)
    return count, shared


@cache
def phi(n):
    result = n
    for p in prime_factors(n):
        result = result // p * (p-1)
    return result


@cache
def mobius_mean(limit, excluded):
    return sum((Fraction(mobius(n), phi(n)) for n in range(1, limit+1)
                if gcd(n, excluded) == 1), Fraction())


def check_shared_modulus_centre():
    count = shared = 0
    for b, excluded in product((6, 10, 18, 30, 49, 72, 105, 121), (1, 10, 33, 70)):
        radical = prod(prime_factors(b))
        for limit in range(1, 55):
            # Multiply the physical unit centre by phi(b), as on the left of (7).
            direct = sum((Fraction(mobius(e)*phi(b), phi(e*b))
                          for e in range(1, limit+1) if gcd(e, excluded) == 1), Fraction())
            partition = sum((Fraction(mobius(d), d) * mobius_mean(limit//d, excluded*b)
                             for d in range(1, min(limit, radical)+1)
                             if radical % d == 0 and gcd(d, excluded) == 1), Fraction())
            assert direct == partition, (b, excluded, limit)
            shared += any(limit >= p and excluded % p for p in prime_factors(b))
            count += 1
    return count, shared


def check_restricted_mobius_convolution():
    def correction(v, excluded):
        # Start with 1/v. Each distinct p not dividing the exclusion adds -1/(p-1).
        return Fraction(1, v) * prod(Fraction(-1, p-1) for p in prime_factors(v)
                                     if excluded % p)

    count = 0
    for excluded, n in product((1, 6, 30, 49, 66, 210), range(1, 151)):
        conv = sum((Fraction(mobius(n//v), n//v) * correction(v, excluded)
                    for v in range(1, n+1) if n % v == 0), Fraction())
        expected = Fraction(mobius(n), phi(n)) if gcd(n, excluded) == 1 else 0
        assert conv == expected
        count += 1
    return count


def check_exponents():
    f = Fraction
    corners = 0
    step = f(1, 10000)
    for dt, de, dx, dy in product((-step, step), repeat=4):
        t, eta = f(".45")+dt, f(".06")+de
        x, y = f(".37")+dx, f(".37")+dy
        w, s = t+eta, x+y
        diagonal = (1-s+eta)/2 + 3*w/2
        off_diagonal = 1-s/2+w/2+t/4
        assert max(diagonal, off_diagonal) < 1-f(1, 500)
        assert eta < min(x, y) <= max(x, y) < w
        assert 0 < 2*w-s < t and 1-s < w
        assert s < 3*w/2 and max(x, y) < f(".5")
        assert (4-7*t-8*eta)/5 < f(".10")
        assert 4-8*max(x, y) > max(x, y)
        corners += 1
    theta = f(7, 32)
    for dn, de, dr, ds in product((-step, step), repeat=4):
        n, e, r, s = f(".10")+dn, f(".06")+de, f(".225")+dr, f(".225")+ds
        base = n+e+5*r+2*s
        assert e < n-step and 2*n+r+2*s < 1-8*step
        assert theta+base < 2-15*step and 2*theta*(n+s-r)+base < 2-15*step
        assert max(f(".5")-r-s, (4-7*(r+s)-5*n)/8) < e < f(1, 16)
        corners += 1
    split_samples = 0
    for i in range(81, 226):
        u = f(i, 1000)
        if u == f(".1"):
            continue
        q1, q2 = (u, f(".06")) if u < f(".10") else (f(".06"), u)
        n, q3 = f(".10"), f(".45")-u
        base = n+q1+5*q2+2*q3
        assert q1 < n and 2*n+q2+2*q3 < 1
        assert theta+base < 2 and 2*theta*(n+q3-q2)+base < 2
        split_samples += 1
    return corners, split_samples


if __name__ == "__main__":
    rectangles, axes = check_centred_rectangles()
    transforms = check_complete_correlation()
    crt, nonunits = check_factorisation()
    centres, shared = check_shared_modulus_centre()
    convolutions = check_restricted_mobius_convolution()
    corners, splits = check_exponents()
    print(f"Centred rectangles: {rectangles}, zero frequencies: {axes}")
    print(f"Complete two-slope transforms: {transforms}")
    print(f"CRT products: {crt}, with a common nonunit frequency factor: {nonunits}")
    print(f"Exact rational centres: {centres}, allowing shared primes: {shared}")
    print(f"Restricted Mobius convolution coefficients: {convolutions}")
    print(f"Exponent box corners: {corners}, asymmetric split samples: {splits}")
