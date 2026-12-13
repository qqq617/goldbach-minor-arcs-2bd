"""Finite identities and exact exponent checks for notes 379–382."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from random import Random

from check_296 import run_lean


def lifts(stats):
    small = (2, 3, 5, 7)
    primes = (11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
    for p, pp, g, a, aa in product(primes, primes, range(1, 16), small, small):
        if (p-pp) % g or gcd(p*pp, g) > 1:
            continue
        lam = pow(p, -1, g)
        i = (pow(p, -1, g*a) - lam)//g
        j = (pow(pp, -1, g*aa) - lam)//g
        if a == aa and (i-j) % a:
            assert (p-pp) % (g*a)
            stats['incompatible'] += 1
            continue
        b = i if a == aa else i + a*((j-i)*pow(a, -1, aa) % aa)
        gap = lcm(a, aa)
        B = g*gap
        b0 = lam+g*b
        assert (p*b0-1) % (g*a) == (pp*b0-1) % (g*aa) == 0
        assert gcd(b0, B) == 1
        u, up = a//gcd(a, aa), aa//gcd(a, aa)
        s, t = up*p, u*pp
        assert gcd(B, p*pp) == 1
        if p != pp:
            assert gcd(t, s) == 1
        if a != aa:
            assert gcd(B, t*s) == a*aa
        for c in (8, 15, 28, 37, 51, 67):
            if gcd(c, a*aa*p*pp) > 1:
                continue
            for yy, h1, h2 in ((1, 1, -1), (-5, 2, 3), (11, -7, 5), (13, up, u)):
                if gcd(c, yy) > 1:
                    continue
                z = c*b+gap*yy
                d = c*lam+g*z
                k = h1*t-h2*s
                assert (d*p-c) % (g*a) == (d*pp-c) % (g*aa) == 0
                assert (d-c*b0-B*yy) == 0
                phase = k*pow(yy*s*t, -1, c)
                mid = a*h1*pow(z*p, -1, c) - aa*h2*pow(z*pp, -1, c)
                assert (mid-phase) % c == 0
                if gcd(g, c) == 1:
                    original = g*(a*h1*pow(d*p, -1, c)-aa*h2*pow(d*pp, -1, c))
                    assert (original-phase) % c == 0
                    stats['original'] += 1
                else:
                    assert gcd(d, c) > 1
                    stats['enlarged'] += 1
                if g % a == 0:
                    stats['a_divides_g'] += 1
                if k == 0:
                    assert p == pp and h1 % up == h2 % u == 0
                    stats['zero'] += 1


def old_factors(stats):
    rng = Random(380)
    for _ in range(12000):
        groups = [1]*5
        primes = [2, 3, 5, 7, 11, 13, 17, 19]
        for prime in primes:
            groups[rng.randrange(len(groups))] *= prime
        s, d, t, v, _ = groups
        Q = s*d*t
        D = gcd(Q, rng.randrange(1, 9000))
        Ds, b0, b1 = [gcd(D, a) for a in (s, t, d)]
        assert Ds*b0*b1 == D
        assert gcd(b0, s*d*v) == 1
        if b1 > 1:
            stats['shared_old'] += 1
        lift = rng.randrange(1, 250)
        assert Q*lift == s*b0*(d*t//b0*lift)
        h = rng.randrange(1, 30)
        assert D*h == Ds*b0*(b1*h)
        if s > 1:
            ell = d*rng.randrange(1, 200)
            if gcd(ell, s*d) != d:
                continue
            # The dual twist uses the reduced modulus, with d in the denominator.
            a = (ell//d)*v*pow(t, -1, s)
            b = pow(d*v*(ell//d), -1, s)
            assert b == pow(a*d*t, -1, s)
            assert (a*d*t-v*ell) % (s*d) == 0
            stats['reduced_twist'] += 1

def costs(stats, key, v, q, s):
    theta = F(7, 64)
    eps = F(1, 10000)
    f, h = v-q, v+q-1
    a = max(0, f+h-s)+eps
    assert 0 < a < f and f+a < v-s and h < s and f+h-s < a
    assert 2*theta*(h+s+a) < h
    for t in (F(0), a/2, a):
        b = s+t
        E = (v+q)/2+3*b/2-1
        assert E+theta+f-a+h/2-s < -eps
        delta = max(F(0), F(1, 4)-b)
        j = min(f/2, max(F(0), 3*(f+t)-25*s/32)/4)
        if key == 'small_pair':
            assert E+j+theta/2+delta/2 < -eps
        else:
            r = b-h
            B = E+delta
            assert s < 7*(s-h) and b < 2*h
            assert B+j+max(F(0), r-6*b/17)/2 < -eps
            assert B+max(theta*b, f/2)-(F(1, 2)-theta)*r < -eps
            assert B+(f-h)/2+t < -eps and B+theta*(b+t)-h/2 < -eps
            for d in (F(0), t):
                assert 7*(r-d) > b-d and 2*(r-d) <= b-d
                assert r-d-6*(b-d)/17 == r-6*b/17-11*d/17
        if t == a and E+theta >= 0:
            stats['plain_second_fails'] += 1
    stats[key] += 1


def boxes(stats):
    rng = Random(382)
    scale = 100000
    samples = [(18750, 18750, 25000, 37500, 56250),
               (13938, 22500, 26062, 37500, 56250),
               (17750, 17750, 27000, 37500, 56250)]
    for _ in range(40000):
        q = rng.choice([56250, 52900, rng.randint(52900, 56250)])
        w = rng.choice([37500, 36500, rng.randint(33900, 42333)])
        x = rng.randint(13938, 21500)
        if x+w > q+21 or 6*x+2*q+scale*F(7, 96) < 199969:
            continue
        y = rng.choice([q+50-w, 60000-w, 35500-x, rng.randint(x, 26000)])
        z = scale-x-y-w
        if x <= y <= z <= w:
            samples.append((x, y, z, w, q))
    for row in samples:
        x, y, z, w, q = [F(i, scale) for i in row]
        assert x+y+z+w == 1 and x <= y <= z <= w
        if y+w >= F(3, 5):
            if w <= F(3, 8):
                costs(stats, 'high_pair', y+w, q, y)
            else:
                costs(stats, 'high_triple', 1-w, q, z)
        elif w >= F(365, 1000) and y+w >= q+F(5, 10000):
            costs(stats, 'small_pair', y+w, q, y)
        elif w >= F(3, 8) and x+y >= F(355, 1000):
            costs(stats, 'low_triple', 1-w, q, z)
        else:
            stats['outside'] += 1


if __name__ == "__main__":
    stats = Counter()
    lifts(stats)
    old_factors(stats)
    boxes(stats)
    print(dict(stats), flush=True)
    for category in ('incompatible', 'original', 'enlarged', 'a_divides_g',
                     'zero', 'shared_old', 'reduced_twist', 'small_pair',
                     'high_pair', 'high_triple', 'low_triple', 'outside',
                     'plain_second_fails'):
        assert stats[category] > 0
    run_lean(382, "AuxiliaryTriple")
