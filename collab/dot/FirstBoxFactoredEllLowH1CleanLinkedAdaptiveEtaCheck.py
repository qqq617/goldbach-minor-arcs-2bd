#!/usr/bin/env python3
"""Adaptive eta real scale and restoration-volume corners."""
from fractions import Fraction as F
from itertools import product

checks=[0]*4
for S,beta,K,h in product((100,130), (F(3,5),F(4,5)), (10,13), (1,4)):
    U=F(S*S)/(S*beta)
    C=K*U
    m=S**4
    L=F(S,K)
    E0=F(h*S**3)/U
    for rho in (F(1,10),F(2,7),F(1),F(2)):
        E=E0*rho
        LB=E*C/h
        La=max(F(1),1/rho)
        assert F(m)/LB==L/rho and F(m)/LB<=L*La
        checks[0]+=1
        for mask in range(16):
            H=K*2
            amp=F(1)
            for i,Ki in enumerate((K,K,H,H)):
                amp*=S if (mask>>i)&1 else L*La*Ki
            assert amp<=S**4*F(H*H,K*K)*La**4
            checks[1]+=1
        if E<=E0:
            assert E/m<=E0/m
            checks[2]+=1

for eta_loss,j,n0 in ((F('.060'),F('.041'),F('.1060')),
                       (F(0),F('.041'),F('.3460')),
                       (F('.050'),F('.055'),F('.1180')),
                       (F('.107'),F(0),F(0))):
    assert n0+2*j+4*eta_loss<=F('.4280')
    assert F('-.2199225')+j+n0/2+2*eta_loss<=F('-.0059225')
    checks[3]+=1
assert all(checks)
print("adaptive eta scale, restored zero subsets, and exact corners",checks)
