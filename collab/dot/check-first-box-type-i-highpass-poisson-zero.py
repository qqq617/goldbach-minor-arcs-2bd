#!/usr/bin/env python3
"""Integer audit of the two distinct zero projections."""
from fractions import Fraction as F
from itertools import product

def unit_constant(p,z):
    # Formal root-sum evaluation on F_p^*: p-1 at zero, -1 otherwise.
    return (p-1) if z%p==0 else -1

cases=0
for p in (3,5,7,11,13,17,19,23,29):
    for i,a in product(range(1,25),range(1,p)):
        c=[((i+2*g*g+g*a)%19)-9 for g in range(p)]
        at0=sum(c)
        avg=sum(c[g]*(1 if g==0 else 0) for g in range(p))
        complete_units=sum(c[g]*unit_constant(p,a*g) for g in range(p))
        off=sum(c[g]*unit_constant(p,a*g) for g in range(1,p))
        assert avg==c[0] and complete_units==p*c[0]-at0 and off==c[0]-at0
        cases+=1

origins=[]; reps=[]
for q,n,p in product(map(F,('.5624','.5625')),
                     map(F,('.28995','.29005')),
                     map(F,('.262265','.26306'))):
    sigma,f=q-p,n-p
    h=2*q+f-1
    for w in (F(0),f):
        base=h-(sigma+f)/2-2*w
        origins.append(base+(w+sigma-n-2*h)/2)
        reps.append(base+(2*w+2*h-n)/2)
assert max(origins)==F('-.15842') and max(reps)==F('-.003465')
print(f"{cases} finite zero-mode projection identities")
print("16 correlated origin and repeated-residue corners: -.1584200, -.0034650")
