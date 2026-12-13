"""Exact checks for 334–335, including the shared-prime cases."""
from collections import Counter
from itertools import product
from math import gcd
from random import Random

from check_296 import run_lean


def lifted_phase():
    seen = Counter()
    for s, t, a, b in product((11*13, 13*17, 11*19), (23*29, 29*31),
                              (3, 5, 7), (3, 5, 7)):
        a, b = (1, 1) if a == b else (a, b)
        m0 = b*s
        inv = pow(a*t, -1, m0)
        for ell, v in product(range(-10, 11), range(1, 21)):
            if not ell or gcd(v, s*t) != 1:
                continue
            d = gcd(ell*v, m0)
            p = m0//d
            assert d in (1, b) and gcd(p, d*t) == 1
            n = ell*v//d
            # Inverting the additive numerator times the exact-divisor width.
            phase = pow(n*inv*d*t, -1, p)
            assert (phase - a*pow(d*n, -1, p)) % p == 0
            seen['raised' if b != 1 else 'equal'] += 1
            if d > 1:
                seen['reduced'] += 1
            if d > 1 and v % b:
                assert ell % b == 0
                assert (phase * (ell//b) * (d*v) - a) % p == 0
            else:
                assert (phase*ell*v-a) % p == 0
        for h, k in product(range(-9, 10), repeat=2):
            value = a*t*h-b*s*k
            assert (value*inv-h) % m0 == 0
            assert value or (h, k) == (0, 0)
            seen['Poisson'] += 1
    return seen


def first_phase():
    seen = Counter()
    for p, r, b, c in product((17, 23, 31, 41, 53, 71),
                               (11, 13, 19, 29, 43, 61),
                               (79, 83), (89, 97)):
        for e in range(1, 9):
            if (p-r) % e:
                continue
            for a in (2, 3, 5, 7):
                if gcd(a, e) != 1 or (p-r) % a:
                    continue
                g = (p-r)//(a*e)
                for shift in (8, 10, 32, 74):
                    if shift % a == 0:
                        continue
                    i = pow(r*b, -1, p*c)
                    m0 = shift*(1+e*b*a*g*i)//p
                    assert m0*p == shift*(1+e*b*a*g*i)
                    assert (p*m0-shift) % (e*b) == 0
                    assert (r*m0-shift) % (e*c) == 0
                    for h in (-11, -1, 1, 6, 13):
                        assert (p*h*m0-shift*h-shift*a*g*h*i*e*b) % (p*e*b*c) == 0
                        seen['CRT'] += 1
                        seen['negative'] += int(g < 0)
    return seen


def second_phase():
    # Each tuple is a pair of independently colored short-prime labels.
    rng = Random(335)
    red = (37, 41, 43, 47, 53, 59, 61, 67, 71)
    blue = (11, 13, 17, 19, 23, 29, 31)
    seen = Counter()
    for g in range(1, 9):
        pool = [(p, r, a, (p-r)//(a*g)) for p, r, a in product(red, blue, (2, 3, 5, 7))
                if (p-r) % (a*g) == 0 and gcd((p-r)//(a*g), a) == 1]
        if not pool:
            continue
        for _ in range(10000):
            p, r, a, e = rng.choice(pool)
            t, u, b, f = rng.choice(pool)
            z, w = rng.randrange(2, 111), rng.randrange(2, 111)
            if gcd(r*u*z, p*t*w) > 1:
                continue
            h, k = rng.randrange(-105, 106), rng.randrange(-105, 106)
            if h*k == 0:
                continue
            assert (p-r)//e == g*a and (t-u)//f == g*b
            s1, s2 = p*r, t*u
            j = a*s2*h-b*s1*k
            num = a*h*t*pow(r*z, -1, p*w)-b*k*p*pow(u*z, -1, t*w)
            assert (num - j*pow(r*u*z, -1, p*t*w)) % (p*t*w) == 0
            shared = (p == t) + (r == u)
            seen['shared ' + str(shared)] += 1
            seen['unequal auxiliaries'] += int(a != b)
            if not j:
                assert h % (s1//gcd(s1, s2)) == 0
                assert k % (s2//gcd(s1, s2)) == 0
                seen['zero'] += 1
    assert all(seen['shared ' + str(z)] for z in range(3)) and seen['zero']
    return seen


def windows():
    # Units of 10^-5. All tests use integers, including the two square roots.
    seen = Counter()
    for x in range(13360, 13601, 2):
        for p in range(49250, 50001, 5):
            for e in range(55500-p, 6251, 5):
                q = p+e
                f, h = x-e, x+p+q-100000
                r = 2*x-h
                assert 18110 <= h <= 19850 and 7110 <= r <= 8850
                assert 7110 <= f <= 8100 and r-x <= -4750
                assert 7*(h+2*x)-32*h <= -8000*32
                assert 7*h+57*(r-x) <= -2050*64
                assert 2*h-p <= -10300 and f+h-2*x == 2*p-100000
                if 7*x+2*p+e > 199995:
                    assert x > 13392
                    continue
                seen['inside'] += 1
                seen['outside 303'] += int(96*(2*q+6*x-199970)+700000 > 0)
                u = 3*x+q-100000
                for g in (0, f//2, f):
                    assert 64*(u-x)+7*100000+32*(h-x)+7*(f-g) <= -1400*64
                    assert 64*(u+g-2*x)+7*100000+32*h+7*(f-g) <= -1100*64
                    total = 64*(2*u+g)+14*(f-g)+32*max(0, 100000+g-8*x)
                    assert total <= -160
    return seen


if __name__ == "__main__":
    print(lifted_phase())
    print(first_phase())
    print(second_phase())
    print(windows(), flush=True)
    run_lean(335, "QuotientPair")
