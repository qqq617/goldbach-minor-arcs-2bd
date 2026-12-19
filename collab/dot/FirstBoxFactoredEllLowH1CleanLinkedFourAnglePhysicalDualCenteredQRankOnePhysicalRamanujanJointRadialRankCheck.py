#!/usr/bin/env python3
"""Joint radial lattice, shared signs, signed zero-divisors and exact corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd
n=0
for M,Q,R,N,A,L,xy,xk in product(
        range(1,16),[35],[55],[385],[1,2,7],[1,3,11],[-3,0,2],[-2,0,5]):
    assert N%Q==N%R==0
    if gcd(M,N*A*L)!=1: continue
    B=L*N
    for ta in range(M):
        oy=A*ta*xy*pow(L*R,-1,M)%M
        ok=-A*ta*xk*pow(L*Q,-1,M)%M
        assert (oy==0)==((ta*xy)%M==0)
        assert (ok==0)==((ta*xk)%M==0)
        for my,mk in [(-2,3),(0,1),(1,-1)]:
            y=A*((N//R)*my*xy-(N//Q)*mk*xk)*pow(B,-1,M)%M
            assert (ta*y-oy*my-ok*mk)%M==0
            n+=1
for s,ex in [(0,'-.0319075'),(1,'-.0318800')]:
    C=F('.7900')+s*F('.3000')
    v=F('.1208425')+(C+F('.060775')-(4+s)*F('.299890')-F('.262215'))/4
    assert v==F(ex)<F('-.0054')
assert F('.0873425')+(2*F('.058775')-2*F('.262215'))/4==F('-.0143775')
print(n,'joint normalized signed CRT records')
