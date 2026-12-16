#!/usr/bin/env python3
import cmath
from fractions import Fraction as F
from itertools import product
from math import gcd, sin, pi
from random import Random

def e(p,t): return cmath.exp(2j*pi*(t%p)/p)
def ds(n): return [d for d in range(1,n+1) if n%d==0]
rng=Random(13422972)
checks=0
for u,beta in product((7,11,13,17,19,23),(4,8,9,12,18,25,27,36)):
    if gcd(u,beta)>1: continue
    for ee in ds(beta):
        r=beta//ee
        for _ in range(6):
            m,s,t0=rng.randrange(1,u),rng.randrange(1,u),rng.randrange(u)
            gamma=[(t0+s*j)%u for j in range(m)]
            assert len(set(gamma))==m
            l,A=rng.randrange(1,u),rng.randrange(1,u)
            sp=s*pow(ee,-1,u)%u
            for v in range(1,u):
                vorig=r*v%u
                old=sum(e(u,vorig*pow(beta,-1,u)*t) for t in gamma)/u
                new=sum(e(u,v*pow(ee,-1,u)*t) for t in gamma)/u
                assert abs(old-new)<1e-10
                w=(sp*v)%u
                w=min(w,u-w)
                assert w>0 and abs(new)<=min(m/u,1/(u*abs(sin(pi*w/u))))+1e-10
                assert ((l*r*v-A)%u==0)==((l*sp*v-A*sp*pow(r,-1,u))%u==0)
                checks+=1
print("reduced CRT / AP kernel / divisor orientation checks:",checks)
corners=list(product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))))
m=F(".1342")
values=[]
for z,s,q in corners:
    h=z+s+q-1
    values.append((m+s-3*z/2,F(".279")-z,m-z/2+F(".2972")-s,2*s+h-F(".279")-2*z,q-2*z))
v=tuple(max(row[j] for row in values) for j in range(5))
assert v==tuple(map(F,("-.00054","-.01095","-.013465","-.105895","-.0174")))
assert (v[0]+v[1])/2==F("-.005745")
assert (v[2]+F("-.00538"))/2==F("-.0094225")
print("exact per-shell maxima:",[float(t) for t in v])
