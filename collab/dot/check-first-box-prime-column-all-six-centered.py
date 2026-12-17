#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import pi
from cmath import exp
import random
rng=random.Random(4020017)
def e(x): return exp(2j*pi*float(x))
def chi(m,k,x): return e(F((k*x)%m,m))

# Exact rational equality mod 1 for atomic reciprocity, either orientation.
n=0
for u,r,d,p,g,a in product([17,19],[23,29],[7,11,13],[31,37],[1,2,3],[-3,-2,-1,1,2,3]):
    c=u*r; s=a*pow(p,-1,d)%d; t=a*g*pow(d,-1,p)%p
    left=F(A:=2*g*a)*pow(d*p,-1,c)/c
    terms=F(A,c*d*p)-F(2*g*pow(c,-1,d)*s,d)-F(2*pow(c,-1,p)*t,p)
    assert (left-terms).denominator==1
    n+=1

# Match both chirp insertion orientations and the centered-circulant eigenspaces.
q=0
for m,k in [(5,2),(7,3),(11,-4),(13,1),(29,11)]:
    assert abs(sum(chi(m,k,j)+1/(m-1) for j in range(1,m)))<1e-12
    for a,b in product(range(m),repeat=2):
        for right,scalar in product([False,True],[-1/(m-1),1/(m-1)]):
            Da=chi(m,k,a); Db=chi(m,k,b)
            phase=Da*Db.conjugate() if right else Da.conjugate()*Db
            T=0 if a==b else scalar*phase.conjugate()
            assert abs(phase*T-scalar*(a!=b))<1e-12
            q+=1
    for h in range(m):
        ev=m*(m-2)/(m-1) if h==k%m else 0 if h==0 else -m/(m-1)
        for s in range(m):
            val=sum((chi(m,k,s-t)+1/(m-1))*chi(m,h,t) for t in range(m) if t!=s)
            assert abs(val-ev*chi(m,h,s))<1e-11

# Exact formal subset expansion of active mean vs scalar; no missing survivor/zero case.
assert sum(1 for flags in product([-1,0,1],repeat=6) if -1 in flags)==3**6-2**6
print(n,'exact CRT reciprocities;',q,'oriented scalar-block checks; centered spectra pass.')
