#!/usr/bin/env python3
"""Exact larger-radial orientation and normalized powers."""
from fractions import Fraction as F
from itertools import product

cases=0
for ey,ek,uy,uk,Ry,Rk in product((1,5),(1,7),(False,True),(False,True),
                                (F(1,3),F(1),F(2),F(5)),
                                (F(1,5),F(1),F(2),F(6))):
    Y=F(1) if ey>1 else (Ry if uy else F(0))
    K=F(1) if ek>1 else (Rk if uk else F(0))
    M=max(1,Y,K)
    if M>1:
        j,k=(Y,K) if Y>=K else (K,Y)
        assert j==M and k/j<=1
    else:
        assert Y*K<=1
    cases+=1

for C,s,x,y in (('.6700',0,'-.0115475','-.00564875'),
                  ('.9700',1,'-.0115200','-.00562125')):
    c=F(C);S=F('.299890')
    assert F('.1208425')+(c-(4+s)*S)/4==F(x)
    assert F('.1543425')+(c+F('.0020')-F('1.311965')-s*S)/4==F(y)
assert F('.9700')-F('.299890')>(F('.9700')+F('.290050'))/2
print(cases)
