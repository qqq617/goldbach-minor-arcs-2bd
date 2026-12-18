#!/usr/bin/env python3
"""Finite checks for independent-u centered natural-dual h-square."""
from itertools import product
from fractions import Fraction
from math import gcd
from random import Random

rng = Random(478022026)
primes = (5, 7, 11, 13, 17, 19, 23, 29, 31)

def matmul(a, b):
    return (
        (a[0][0]*b[0][0]+a[0][1]*b[1][0], a[0][0]*b[0][1]+a[0][1]*b[1][1]),
        (a[1][0]*b[0][0]+a[1][1]*b[1][0], a[1][0]*b[0][1]+a[1][1]*b[1][1]),
    )

def det(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]

def adj(a):
    return ((a[1][1], -a[0][1]), (-a[1][0], a[0][0]))

def sh(j):
    return ((1, j), (0, 1))

def check(a, u, h, k, z, j):
    hs = [h, [h[i] + u[i]*k[i] for i in range(2)]]
    assert all((hs[i][i2]*z[i2]-a) % u[i2] == 0
               for i, i2 in product(range(2), repeat=2))
    ns = [[(hs[i][i2]*z[i2]-a)//u[i2] for i2 in range(2)] for i in range(2)]
    delta = u[1]*z[0]-u[0]*z[1]+j*u[0]*u[1]
    x = [((h[i], ns[0][i]), (u[i], z[i])) for i in range(2)]
    gamma = matmul(x[1], adj(matmul(x[0], sh(j))))
    assert det(gamma) == a*a and gamma[1][0] == delta
    shifted = matmul(matmul(sh(k[1]), gamma), sh(-k[0]))
    for i, g in enumerate((gamma, shifted)):
        hh, nn = hs[i], ns[i]
        m = hh[1]*nn[0]-hh[0]*nn[1]+j*hh[0]*hh[1]
        assert u[0]*u[1]*m == delta*hh[0]*hh[1]-a*(u[1]*hh[1]-u[0]*hh[0])
        assert g[0][1] == -m
        if not m:
            assert (delta*hh[0]-a*u[1])*(delta*hh[1]+a*u[0]) == -a*a*u[0]*u[1]
            if delta:
                assert hh[0] and hh[1]
            else:
                assert u[1]*hh[1] == u[0]*hh[0]
        for p in primes:
            if (u[0]*u[1]*hh[0]*hh[1]*a) % p:
                b = [(z[i2] - a*pow(hh[i2], -1, p))*pow(u[i2], -1, p)
                     for i2 in range(2)]
                assert all((b[i2] - nn[i2]*pow(hh[i2], -1, p)) % p == 0
                           for i2 in range(2))
                assert (m % p == 0) == ((b[0]-b[1]+j) % p == 0)
                jr = (j-m*pow(hh[0]*hh[1], -1, p)) % p
                assert {t for t in range(p) if
                        (m + (t-j)*hh[0]*hh[1]) % p == 0} == {jr}
    if not delta:
        d = gcd(*u)
        for uu, zz in zip(u, z):
            v = uu//d
            assert zz % v == a % v == 0
    if gamma[0][1] == shifted[0][1] == delta == 0:
        assert u[1]**2*k[1] == u[0]**2*k[0]
    return delta, gamma[0][1], shifted[0][1]

for _ in range(9000):
    a = rng.randrange(2, 1000)
    u = [rng.randrange(2, 55) for _ in range(2)]
    h = [rng.choice([v for v in range(-3*uu, 3*uu) if gcd(v, uu) == 1])
         for uu in u]
    k = [rng.choice([-3, -2, -1, 1, 2, 3]) for _ in range(2)]
    z = [a*pow(hh, -1, uu) % uu + uu*rng.randrange(-7, 8)
         for uu, hh in zip(u, h)]
    check(a, u, h, k, z, rng.randrange(-13, 14))

# Genuine unequal primitive quotient labels with A nonunit in both u's.
# This fixture is for the zero identities, not a choice of the dyadic prime frame.
assert check(221, [91, 119], [17, 13], [289, 169], [468, 612], 0) == (0, 0, 0)
assert check(221, [91, 119], [17, 13], [289, -169], [468, 612], 0)[0:2] == (0, 0)
assert check(221, [91, 119], [17, 13], [289, 169], [377, 612], 1) == (0, 0, 0)

for U0 in range(1, 30):
    for D in range(1, 2*U0+2):
        n = sum(gcd(u, v) >= D for u, v in product(range(U0, 2*U0+1), repeat=2))
        cover = sum((2*U0//d - (U0-1)//d)**2 for d in range(D, 2*U0+1))
        assert n <= cover <= 18*U0*U0/D

def exponents(s, g):
    u = (1-s-g)/2
    return (
        s-Fraction(150000, 1000000), s-u,
        s-2*g-2*u, 2*s-4*g-2*u,
        -u, s-g-2*u, 2*s-2*g-2*u,
    )

values = [exponents(Fraction(s, 1000000), Fraction(g, 1000000))
          for s, g in product((147645, 147655), (27200, 28250))]
got = tuple(2000000*max(col) for col in zip(*values))
want = (-4690, -528785, -1463780, -1277270, -824095, -1409380, -1168470)
assert got == want and max(got) < 0
print("9000 generated CRT/sign cases, three explicit nonunit-A zero cases, exact gcd cover, seven corner maxima:", want)
