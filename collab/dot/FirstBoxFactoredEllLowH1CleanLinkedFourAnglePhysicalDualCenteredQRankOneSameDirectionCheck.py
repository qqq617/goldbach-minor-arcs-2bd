"""Exact ξ-unit local Fourier, T carrier, and inactive pattern checks."""
from itertools import product
from math import gcd
from fractions import Fraction as F

local=0
for p in (3,5,7,11):
    for slope,a,b in product(range(p),repeat=3):
        hist=[0]*p
        for r in range(p):
            for xi in range(1,p):
                hist[(a*r+b*xi)%p]+=p*int((r+slope*xi)%p==0)-1
        assert len(set(hist[1:]))==1
        actual=hist[0]-hist[1]
        expect=0 if a==0 else p*(p*int((b-a*slope)%p==0)-1)
        assert actual==expect
        local+=1

def canon(x,d):
    return (x+d//2)%d-d//2

carrier=hit=0
for f,t in product((2,3,5,6,7),(3,5,7,8,9,11)):
    d=f*t
    for ar in (1,2,3,5,6,7):
        if f%ar:
            continue
        c=f//ar
        for r0,x0,nu in product((-5,-1,0,1,4),(1,2,3,5,8),(-5,-2,-1,1,2,7)):
            if gcd(r0,x0)!=1 or nu*x0%t==0:
                continue
            for mult in (1,5,7):
                if gcd(mult,d)>1:
                    continue
                A0=canon(mult*nu,d)
                assert A0
                for h,a in product((-5,-1,0,1,4),(-4,-1,1,2,5)):
                    D=d*a*r0+ar*x0*(d*h-A0)
                    assert D and D%d
                    for p in (5,7,11,13,17):
                        if gcd(d*x0*a,p)>1:
                            continue
                        z=(-r0*pow(f*x0,-1,p))%p
                        C=d*h-A0-d*a*c*z
                        assert C and C%d
                        if C%p==0:
                            assert D%p==0
                            hit+=1
                        carrier+=1

patterns=0
f,t,ar,d,A0=6,7,3,42,5
colors=((11,13),(17,19),(23,29),(31,37))
for r0,x0,h,a in product((-4,-1,0,3),(1,2,5),(-2,-1,0,1,3),(-4,-1,1,3,7)):
    if gcd(r0,x0)!=1:
        continue
    D=d*a*r0+ar*x0*(d*h-A0)
    assert D
    for flags in product((0,1),repeat=4):
        expected=F(1)
        for color,flag in zip(colors,flags):
            vals=[]
            for p in color:
                z=(-r0*pow(f*x0,-1,p))%p
                C=d*h-A0-d*a*(f//ar)*z
                vals.append(F(int(C%p==0)) if flag else F(1,p))
            count=sum(vals)
            upper=(sum(D%p==0 for p in color) if flag else sum(F(1,p) for p in color))
            assert count<=upper
            expected*=upper
        total=F(0)
        for tup in product(*colors):
            val=F(1)
            for p,flag in zip(tup,flags):
                z=(-r0*pow(f*x0,-1,p))%p
                C=d*h-A0-d*a*(f//ar)*z
                val*=F(int(C%p==0)) if flag else F(1,p)
            total+=val
        assert total<=expected
        patterns+=1
assert (F('.0085')-F('.1340'))/2==F('-.06275')
print('exact local Fourier, carrier, active hit, harmonic pattern checks:',
      local,carrier,hit,patterns)
