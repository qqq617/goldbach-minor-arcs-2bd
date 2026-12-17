#!/usr/bin/env python3
"""Companion finite Hecke-record tests and exact corners; not a spectral proof."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm, isqrt


def divs(n):
    a = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return a + [n // d for d in a if d*d != n]


def factor(n):
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            yield p, e
        p += 1
    if n > 1:
        yield n, 1


@lru_cache(None)
def eigen(n):
    ans = F(1)
    for p, e in factor(n):
        eig_p = F((p % 9)-4, 3)
        a, b = F(1), eig_p
        for _ in range(1, e):
            a, b = b, eig_p*b-a
        ans *= b
    return ans


hec = rec = 0
# Moduli simulate the good-prime condition; oldspace/cusp compatibility is
# in the prose, not in a finite recurrence model.
for Q, A, g0, b in product([101*103, 2*7, 3*11], range(2, 33), range(1, 13), range(1, 17)):
    B = A*g0
    if gcd(B*b, Q) != 1:
        continue
    for v in divs(B):
        v0 = lcm(v, b)
        b0 = v0//v
        assert b % b0 == 0
        for r in divs(b0):
            vp = v0*r
            assert vp % b == 0 and B*b*b % vp == 0 and gcd(vp, Q) == 1
            assert vp % v == 0 and b % r == 0
            a, c = B//v, b0//r
            inds = []
            for j0 in divs(gcd(a, c)):
                assert b % j0 == 0
                j = a*c//j0**2
                assert 1 <= j <= A*g0*b and gcd(j, Q) == 1
                assert (A*g0*b) % j == 0
                inds.append(j)
                rec += 1
            assert eigen(a)*eigen(c) == sum(map(eigen, inds))
            hec += 1
print(hec, "good Hecke products;", rec, "fixed records")


D = {k:list(map(F, v)) for k,v in {
    'x': ('.14995','.15005'), 'y': ('.25995','.26005'),
    'q': ('.5624','.5625'), 's': ('.199815','.20006'),
    'w': ('.002740','.003210')}.items()}
out=[]
for x,y,q,s,w in product(*D.values()):
    n=x+y-w
    p=q-s
    f=n-p
    h=2*q+f-1
    assert F(0)<f<min(y,s) and y/4<h<min(y,s)
    assert y/3<y-h<3*y/5 and n+s<F(2,3)
    assert 10*y<27*h and 20*y<67*h
    assert 10*y-27*h+27*f==10*y-54*q+27
    out.append([f,n+s,2*f+h-y,(2*h-q+f)/2,
        (3*q+17*f/4-F(7,4)-y/2)/2,
        (q+f+3*y/2-1+max(0,F(1,4)+f/4-y))/2,
        10*y-54*q+27])
mx = list(map(max, zip(*out)))
fm = min(x[0] for x in out)
want = list(map(F, ('.045020','.607420','-.000190','-.088870','-.000745','-.000650','-.769100')))
print(len(out), "rational corners;", "f min", fm, "maxima", mx)
assert fm == F('.044005') and mx == want
