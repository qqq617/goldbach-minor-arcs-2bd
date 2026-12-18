#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
S = tuple(map(F, (".147645", ".147655")))
G = tuple(map(F, (".027200", ".028250")))
T = F(7,64)
Z = F(0)
plus = lambda x: max(Z,x)
M = F(".253400")
C = max((7*s-1)/2+T-M/2 for s in S)
assert C == F("-.0005325")
for i,s,g in product((0,1),S,G):
    rho=((4+i)*s-g)/2
    assert rho>M/2
    assert (s-g)/2>0
    assert (2+i)*s+g<(4+i)*s
    assert 3*s<(5+i)*s
    assert -1+2*T<0
print("direct",C)
for i,low,expect in ((0,F(".235000"),-F(71,150000)),
                     (1,F(".162000"),-F(899,1200000))):
    vals,holo=[],[]
    # Every kink is an affine function of sigma. Verify their order is
    # constant (apart from ties) before taking the piecewise affine corners.
    def knots(s):
        q=(5+i)*s
        z=(low,s,2*s,q-F(1,2),(9*s-q)/2,3*s)
        return z
    a,b=map(knots,S)
    for j,k in product(range(len(a)),repeat=2):
        assert (a[j]-a[k])*(b[j]-b[k])>=0
    for s in S:
        q=(5+i)*s
        D=(7*s-1)/2
        assert s<low<2*s<3*s
        for beta in knots(s):
            if not low<=beta<=3*s:
                continue
            L=min(Z,max(-beta,-s),s-beta)/2
            vals.append(D+T/3+L+plus(F(1,2)+beta-q)/3
                             +plus(9*s-2*beta-q)/6)
            holo.append(D+L)
    assert max(vals)==expect
    assert max(holo)==F("-.057035")
    print(i,"b>=A^",low,"Maass",max(vals),"holomorphic",max(holo))
