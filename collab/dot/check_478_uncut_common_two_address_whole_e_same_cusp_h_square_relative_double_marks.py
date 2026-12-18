#!/usr/bin/env python3
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random
R = Random(4780043)
for _ in range(12000):
    p=R.choice((5,7,11,13,17,19,23,29,31,37))
    A=R.randrange(1,p)
    a,b,c,d=(R.randrange(p) for _ in range(4))
    det=(a*d-b*c)%p
    if not det:
        continue
    # Modify the second column so the exact finite determinant has unit value A^2.
    factor=A*A*pow(det,-1,p)%p
    b=b*factor%p
    d=d*factor%p
    k1=R.randrange(-12,13)
    d1=(d-k1*c)%p
    roots=[k2 for k2 in range(p) if (b-k1*a+k2*d1)%p==0]
    if roots:
        assert gcd(d1,p)==1 and len(roots)==1
        k2=roots[0]
        assert (a+k2*c)*d1%p==A*A%p
    u1,u2,H1,H2,J1,J2=(R.randrange(1,p) for _ in range(6))
    jr=((u1*J2-u2*J1)*pow(u1*u2,-1,p))%p
    assert (u2*J1-u1*J2+jr*u1*u2)%p==0
    k2=((u1*H1-u2*H2+u1*u1*k1)*pow(u2*u2,-1,p))%p
    assert (u2*(H2+u2*k2)-u1*(H1+u1*k1))%p==0
    N0=R.randrange(-p,p)
    pinned=(-N0*pow(J2,-1,p))%p
    assert (N0+pinned*J2)%p==0
f=lambda x: Fraction(x,1_000_000)
pts=list(product((f(147645),f(147655)),(f(27200),f(28250))))
assert min((1+g-3*s)/2 for s,g in pts)==Fraction(584235,2_000_000)
assert max(max(-g,-s)/2 for s,g in pts)==f(-13600)
print("12000 generated finite flag/pinning cases and exact frame corners")
