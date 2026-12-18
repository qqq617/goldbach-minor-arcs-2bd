#!/usr/bin/env python3
"""Exact j=3/j=6 corners, exceptional floors and finite Hecke product supports."""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,prod
from random import Random

D=1_000_000
th=F(7,64)
pts=list(product((F(147645,D),F(147655,D)),(F(27200,D),F(28250,D))))
rows=((0,0,3,F(205000,D),(0,1),-8645),
      (1,1,3,F(215000,D),(1,),-3025),
      (1,0,3,F(215000,D),(0,1),-3025),
      (1,1,6,F(104000,D),(0,),-2435))
for root,char,j,v,opts,want in rows:
    vals=[]
    for (s,g),i in product(pts,opts):
        u=(1-s-g)/2
        q=(4+root+i)*s
        E=2*s-g-u+v/2+th/j-i*s/2+char*s/2+max(0,j*v+char*s/2-q)/(2*j)
        vals.append(E)
        z0=F(1,2)+(3*s+v)/2-3*s-g-u-i*s/2
        assert z0 <= F(-53745,D)
        if root:
            # After the left weight the arch costs the radius (g-v)/2, if positive.
            if v<g:
                assert F(j-1,2*j)*(9*s-1-2*g) > g/2
            else:
                assert (g-v)/2<=0
            # The v<g case also covers every smaller dyad, if any.
            assert F(j-1,2*j)*(9*s-1-2*g) > g/2
        else:
            # For v<(s+g), the right radius is active even at b=1.
            assert 4*s>3*(s+g)
            assert F(17,6)*s-F(1,3)-g/2>0
            assert 2*th*F(j-1,j)<F(1,2*j)
    got=max(vals)
    assert got==F(want,6_000_000)
    print("root,char,j,v",root,char,j,v,"maximum numerator/(6e6)",want)

def divs(m):
    return [d for d in range(1,m+1) if m%d==0]
R=Random(4783006)
for j,n0 in ((3,2200),(6,2200)):
    for _ in range(n0):
        items=[R.randint(1,30) for _ in range(j)]
        paths={1:1}
        for a in items:
            nxt={}
            for old,mu in paths.items():
                for d in divs(gcd(a,old)):
                    m=a*old//(d*d)
                    nxt[m]=nxt.get(m,0)+mu
            paths=nxt
        p=prod(items)
        for m,c in paths.items():
            assert p%m==0 and isqrt(p//m)**2==p//m and c>=1
print("exact corners and 4400 finite Hecke prime/divisor chain supports")
