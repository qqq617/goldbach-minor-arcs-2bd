"""Finite checks for notes 336–337. No floating-point comparisons."""
from collections import Counter
from itertools import product
from math import gcd
from random import Random

from check_296 import run_lean


def check_lift():
    # Compare coefficient by coefficient in the group algebra of Z/(a*c).
    count = Counter()
    for a, c, g in product((3, 5, 7), range(2, 39), range(1, 13)):
        if gcd(a, c*g) != 1:
            continue
        units = [x for x in range(1, c) if gcd(x, c) == 1]
        fibers = [[] for _ in range(c)]
        for x in units:
            fibers[g*x % c].append(x)
        assert max(map(len, fibers)) <= gcd(g, c)
        for i, xs in enumerate(fibers):
            if gcd(g, c) == 1:
                assert len(xs) == int(gcd(i, c) == 1)
                for x in xs:
                    assert (pow(x, -1, c) - g*pow(i, -1, c)) % c == 0
                    count['unit'] += 1
            else:
                count['extra'] += len(xs)
                count['multiple'] += int(len(xs) > 1)
        for s, t in ((41, 41), (41, 41+a*g), (43, 43+2*a*g)):
            if gcd(s*t, c*a) != 1:
                continue
            for h1, h2, j in ((-5, 3, -4), (2, 2, 0), (7, -9, 3)):
                x0 = 30
                k = t*h1-s*h2
                freq, kl, wrong = Counter(), Counter(), Counter()
                for d in range(c*pow(s, -1, a) % a, a*c, a):
                    assert (d*t-c) % a == 0
                    for x in fibers[d % c]:
                        numerator = h1*pow(x*s, -1, c)-h2*pow(x*t, -1, c)
                        freq[(a*a*x0*numerator+d*j) % (a*c)] += 1
                for y in units:
                    b = x0*k*pow(s*t*y, -1, c)
                    phase = c*j*pow(s, -1, a)
                    kl[(phase + a*(b+g*j*y)) % (a*c)] += 1
                    wrong[(phase + a*(b*g+j*y)) % (a*c)] += 1
                assert freq == kl
                count['crt'] += sum(freq.values())
                count['zero'] += int(j == 0)
                if kl != wrong:
                    assert gcd(g, c) > 1
                    count['not interchangeable'] += 1
    assert count['multiple'] and count['not interchangeable']
    return count


def divisors(a):
    return [d for d in range(1, a+1) if a % d == 0]


def mobius(n):
    value = 1
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % (p*p) == 0:
            return 0
        if n % p == 0:
            n //= p
            value *= -1
    assert n == 1
    return value


def eigen(n):
    # A multiplicative integral specialization of the unramified Hecke ring.
    m = 1
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x, y = 0, 1
        while n % p == 0:
            n //= p
            x, y = y, (p % 7 - 3)*y-x
        m *= y
    assert n == 1
    return m


def two_hecke():
    seen = Counter()
    rng = Random(337)
    for _ in range(20000):
        A, g, k, j = (rng.randrange(1, 38) for _ in range(4))
        result = 0
        for v, u in product(divisors(gcd(A, k)), divisors(gcd(g, j))):
            for d in divisors(gcd(A//v, g//u)):
                n = A*g//(v*u*d*d)
                assert n*v*u*d**2 == A*g
                result += mobius(v)*mobius(u)*eigen(n)*eigen(j//u)*eigen(k//v)
                seen['terms'] += 1
                seen['both'] += int(u > 1 and v > 1)
                seen['common'] += int(d > 1)
        assert result == eigen(A*k)*eigen(g*j)
        seen['products'] += 1
    return seen


def scales():
    # All exponents in units of 1/100000.  q, n and y use the grid below.
    seen = Counter()
    for n in range(57050, 57761, 5):
        for s in range(28100, n//2+1, 5):
            # Largest possible x from w >= z. Check existence for given q.
            x = 100000-2*n+s
            if x <= 13392:
                continue
            for q in range(52900, 56251, 20):
                if (2*q+6*x-199970)*96+700000 < 0:
                    continue
                f, h = n-q, n+q-100000
                r = s-h
                L = 2*n+3*s-200000
                a = max(10, L+5)
                if q <= 53470:
                    assert 100000+f <= 4*s and s <= 4*h
                    assert 67*L + max(0, 10*s-27*h) <= -4*134
                    seen['direct'] += 1
                    continue
                if a > 1600 or a+5 > f or 279*a+16*s-64*h > -640:
                    assert q > 55050 and x < 13763 and n > 57490 and s > 28690
                    seen['left'] += 1
                    continue
                assert L-a <= -5 and 40*s <= 100*r <= 65*s and 100*a <= 6*s
                assert 7*a+2800 <= min(r, h) and a+h <= 15610
                assert 32*a+7*(h+s)-32*h <= -200*32
                assert 96*a+7*s-25*r <= -50*32
                assert 4*s-100000-f >= 8100
                assert 16*(100000+f)-64*s+32*a+7*7950 <= -700*32
                assert 2*f+h-s-a <= -8200 and 2*h-q <= -28000
                assert 64*f+700000+32*h-64*s <= -5000*64
                seen['spectral'] += 1
                if q < 54500 or 16*(L-1030) > 7*(q-56250):
                    seen['outside 333'] += 1
    assert all(seen[t] for t in ('left', 'direct', 'spectral', 'outside 333'))
    return seen


if __name__ == "__main__":
    print(check_lift())
    print(two_hecke())
    print(scales(), flush=True)
    run_lean(337, "LiftedColumn")
