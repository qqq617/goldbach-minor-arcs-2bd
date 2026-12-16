#!/usr/bin/env python3
"""Exact all-tag gates, Kummer principal, and shape checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
import cmath

u=5
inside=[u,7,11]
outside=[13,17]
Q=prod(inside)
P=prod(outside)
tags=[(prod(p for p,b in zip(inside,bits[:3]) if b),
       prod(p for p,b in zip(outside,bits[3:]) if b),
       (-1)**sum(bits)) for bits in product([0,1],repeat=5)]
cases=0
for L in range(-5,9):
    for X in range(-300,301):
        signed=F(0)
        for ei,eo,sgn in tags:
            if X%(P//eo):
                continue
            J=X//(P//eo)
            j=ei*J
            if (j+ei*eo*L)%Q==0:
                assert (X+P*L)%(Q//ei)==0
                assert F(j,ei*eo*Q)==F(X,P*Q)
                signed+=F(sgn,ei*eo)
        expect=prod((int((X+P*L)%v==0)-F(1,v) for v in inside),start=F(1))
        expect*=prod((int(X%v==0)-F(1,v) for v in outside),start=F(1))
        assert signed==expect
        cases+=1

for X,A,B,t in product(range(u),repeat=4):
    lhs=sum(int((X+s*A+t*B)%u==0)-F(1,u) for s in range(u))
    assert lhs==u*(int((X+t*B)%u==0)-F(1,u)) if A==0 else lhs==0

# Exact principal/no-active coefficient checked at zero and on unit mean.
for p in [7,11,13]:
    for C in range(p):
        wave=[int((x+C)%p==0)-F(1,p) for x in range(p)]
        gamma=F(p*int(C==0)-1,p-1)
        principal=[gamma*(int(x==0)-F(1,p)) for x in range(p)]
        assert principal[0]==wave[0]
        assert sum(principal[1:])==sum(wave[1:])
        if C==0:
            assert principal==wave

# Exact periodic X-Poisson prefactor. For an integer harmonic r, summing X
# over a mod-d fiber within a full PQ block returns PQ/d, not 1/d.
for D in [1,5,7,11,35,55,Q,P*Q]:
    kappa=P*Q//D
    for r in [0,1,kappa,2*kappa,kappa+1]:
        # finite geometric Fourier gate and correct cancellation with 1/kappa
        expect=kappa if r%kappa==0 else 0
        if kappa<=231:
            g=sum(cmath.exp(-2j*cmath.pi*r*i/kappa) for i in range(kappa))
            assert abs(g-expect)<1e-8
        assert F(expect,kappa)==int(r%kappa==0)

for p,v,d2 in product([13,17,19],range(-32,33),range(-4,5)):
    if d2:
        assert int((v*d2)%p==0)==int(v%p==0)

for H,H0,S in [(F('.152735'),F('.150035'),F('.300185'))]:
    for a,b,c,d in product([H,H0],repeat=4):
        L1,M1,L2,M2=max(a,b),min(a,b),max(c,d),min(c,d)
        Lm,Lp=min(L1,L2),max(L1,L2)
        pref=M1+M2+Lm-3*S
        short=2*S-Lm-M1
        assert pref+short+3*S+Lp==M2+Lp+2*S<=2*H+2*S
vertices=list(product([F('.28995'),F('.29005')],
                      [F('.29989'),F('.300185')],
                      [F('.5624'),F('.5625')]))
rel=[(z+2*s+2*q-2,3*z+2*q-2) for z,s,q in vertices]
assert tuple(map(max,zip(*rel)))==(F('.01542'),F('-.00485'))
print(cases,"exact all-tag X identities; s-gates, principal expansion, PQ/D prefactor and 8 corners")

