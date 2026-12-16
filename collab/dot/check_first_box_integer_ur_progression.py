"""Finite arithmetic and exact exponent checks for FirstBoxIntegerURProgression.

Root-of-unity Fourier comparisons use complex arithmetic. Congruence,
progression, Möbius and parameter checks are integer/rational exact.
"""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def e(q, a):
    return exp(2j * pi * ((a % q) / q))


def units(q):
    return [x for x in range(q) if gcd(x, q) == 1]


def ram(q, a):
    return sum(e(q, a * x) for x in units(q))


def klo(q, a, b):
    return sum(e(q, a * x + b * pow(x, -1, q)) for x in units(q))


def close(a, b, scale=1):
    assert abs(a-b) <= 3e-9 * max(scale, abs(a), abs(b), 1), (a, b, scale)


fibres = noncoprime = exponents = 0
D = 17 * 19 * 23 * 29
for u, r in product(range(2, 16), repeat=2):
    c = u*r
    invD = pow(D, -1, c)
    assert invD % u == pow(D, -1, u)
    actual = [x+u*h for x in units(u) for h in range(r)]
    assert sorted(actual) == [X for X in range(c) if gcd(X,u) == 1]
    fibres += len(actual)
    noncoprime += (gcd(u, r) > 1) * len(actual)
    for x, n in product(units(u), range(-2*r, 2*r+1)):
        phases = [(n * invD * (x+u*h)) % c for h in range(r)]
        if n % r == 0:
            assert set(phases) == {r * ((n//r)*pow(D,-1,u)*x % u)}
        else:
            d = gcd(n, r)
            assert sorted((p-phases[0]) % c for p in phases) == sorted(
                [u*d*a for a in range(r//d)] * d
            )
        exponents += 1

means = 0
for u in range(2, 24):
    R = units(u)
    weights = [((13*a+6) % 7)-2 for a in range(u)]
    # The finite analogue of the Poisson coefficients, exact sign convention.
    what = [sum(weights[a]*e(u, -j*a) for a in range(u))/u for j in range(u)]
    L = sum(weights[a] for a in R)
    for g in range(u):
        raw = sum(weights[a]*e(u, g*pow(a,-1,u)) for a in R)
        unit_mean = L*ram(u, g)/len(R)
        projected = sum(
            what[j]*(klo(u,j,g)-ram(u,j)*ram(u,g)/len(R))
            for j in range(1,u)
        )
        close(raw-unit_mean, projected, u)
        close(raw, sum(what[j]*klo(u,j,g) for j in range(u)), u)
        assert set((-a*pow(x,-1,u)) % u for x in R for a in [R[0]]) == set(R)
        means += 1

factors = (5,7,11,13)
D = prod(factors)
crts = 0
for u,A,k,j in product((2,3,4,6,8,9), (1,2,3), (-2,-1,1,2),(0,1,2)):
    # A need not be a unit modulo u after the Mobius split; only (Ak,D)=1.
    assert gcd(A*k*u,D) == 1
    c = u*D
    loc = klo(u,j,-A*k*pow(D,-1,u))
    # Each individual right local factor is the unit Ramanujan sum -1.
    for p in factors:
        t = pow(c//p,-1,p)
        close(klo(p,j*D*t,-A*k*t), -1)
    close(klo(c,j*D,-A*k), loc, u)
    crts += 1

corners = list(product((F('.28995'),F('.29005')),
                       (F('.29989'),F('.300185')),
                       (F('.5624'),F('.5625'))))
# Note 534 also constrains the minimum sigma-z, and f separately; the
# largest bounds below are valid even on the full rectangular hull.
for z,s,q in corners:
    h = z+s+q-1
    f = z+s-q
    assert f+1+h-2*s == 2*z
    assert 1+f+h == 2*(z+s)
    assert 2*h-s <= F('.005285') < F('.006')
    assert -f <= F('-.02734')
    assert -f+s-z == q-2*z <= F('-.0174')
    assert -f+h-2*s < F('-.4')
    assert -f+2*h-s <= F('-.02245')

print(f'{fibres} progression representatives ({noncoprime} noncoprime), '
      f'{exponents} exponent fibres, {means} unit centres, {crts} CRT tests, '
      f'{len(corners)} exact parameter corners')

reducers = 0
D = 47*53*59*61
for u in range(2, 44):
    for v in range(2,u+1):
        if u % v:
            continue
        g = u//v
        for A0 in units(v):
            A = g*A0
            assert gcd(A,u) == g
            hist = {x:0 for x in units(v)}
            for x in units(u):
                hist[(A//g*x) % v] += 1
            assert set(hist.values()) == {len(units(u))//len(units(v))}
            assert max(hist.values()) <= g
            for r in range(2, 6):
                assert gcd(D,u*r) == 1
                x = next(iter(hist))
                for h in range(r):
                    X = g*(x+v*h)
                    assert (X*pow(D,-1,u*r)) % (u*r) == \
                           g*((x+v*h)*pow(D,-1,v*r) % (v*r))
                    reducers += 1
for z,s,q in corners:
    f=z+s-q
    eta=F('.017')
    assert max(-2*eta,s-z-eta,-f-eta,s-z-f) <= F('-.006765')
    assert F('.02447') <= 3*s+2*q-2 <= F('.025555')
print(f'{reducers} gcd reductions and 8 large-gcd / uncancelled-axis corners')
