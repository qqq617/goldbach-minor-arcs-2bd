"""Finite checks for 415.  No distribution is assumed in these samples."""

from collections import Counter
from fractions import Fraction as Q
from math import gcd
from random import Random


def finite():
    from check_414 import exps
    data = Counter()
    rng = Random(415)
    primes = (23, 29, 31, 37, 41, 43, 47, 53, 59, 61)
    for A in (840, 1438, 2018, 4096, 6550):
        for c in range(151, 205):
            d = rng.randrange(13, 120)
            r = rng.randrange(1, 7)
            if gcd(c, d) != 1 or gcd(c*d, A*r) != 1:
                continue
            b = (-A*r*pow(d, -1, c)) % c
            assert 0 < b < c and gcd(b, c) == 1
            # Direct congruence and factor in a progression, both inclusive.
            for s in primes:
                if A % s == 0:
                    continue
                left = {(j,(b+c*j)//s) for j in range(17) if (b+c*j)%s == 0}
                right = {((s*y-b)//c,y) for y in range(1, (b+c*16)//s+1)
                         if (d*s*y + A*r) % c == 0}
                assert left == right and len(left) <= 1
                data['progressions'] += 1
                data['hits'] += len(left)
                data['excluded'] += c % s == 0
            for j in range(17):
                assert b+c*j < 23**3
                assert sum((b+c*j) % s == 0 for s in primes) <= 2
                data['rows'] += 1

            def counts(I, J, i):
                m = Q(0)
                n = 0
                for s in primes:
                    if s not in I or s % r != i or A % s == 0:
                        continue
                    m += Q(len(J), s)
                    n += sum((b+c*j)%s == 0 for j in J)
                return n, m

            for _ in range(80):
                i = rng.randrange(r)
                if gcd(i, r) != 1:
                    continue
                x, y = rng.randrange(23, 60), rng.randrange(17)
                l, t = rng.randrange(1, 13), rng.randrange(1, 9)
                I = range(x, min(62, x+l))
                J = range(y, min(17, y+t))
                I1 = range(23+3*((I.start-23)//3), min(62,23+3*((I.stop-23+2)//3)))
                J1 = range(2*(J.start//2), min(17, 2*((J.stop+1)//2)))
                n, m = counts(I, J, i)
                nn, mm = counts(I1, J1, i)
                assert n <= nn and m <= mm
                assert max(0,n-m) <= max(0,nn-mm)+mm-m
                g = Q(rng.randrange(1,100),21)
                h = g*Q(rng.randrange(10),10)
                assert g*n-h*m <= g*max(0,n-m)+(g-h)*m
                data['rectangles'] += 1
                data['strict'] += n < nn
                data['positive'] += n > m
                delta = Q(1,4)
                E = n-m
                assert max(E,0) <= delta+max(E-delta,0)
                if E > delta:
                    assert E**2 <= 4*(E-delta/2)**2
                    data['threshold'] += 1
                if E > 1:
                    assert E <= E**2
                    data['high'] += 1
    assert max(t[-1] for t in exps()) == Q(-2246,100000)
    print(data, 'vertices', len(list(exps())))


if __name__ == '__main__':
    from check_296 import run_lean
    finite()
    run_lean(415, 'UpperProgression')
