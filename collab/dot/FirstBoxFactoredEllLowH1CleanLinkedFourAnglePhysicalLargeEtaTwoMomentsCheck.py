#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
cases=pts=0
for p,d,B,w0 in product((13,17,19,23),(5,7,8,9),(-17,-13,-11,1,5,13,17,19),range(1,5)):
    if gcd(d*B,p)>1 or w0>=d:continue
    DS=(-4,-1,2,3)
    rs=[(B*D-w0*pow(d,-1,p))%p for D in DS]
    assert len(rs)==len(set(rs))
    ws=[F(2),F(-3,2),F(1,7),F(-1)]
    vals=[sum(a*(int(x==r)-F(1,p)) for r,a in zip(rs,ws)) for x in range(p)]
    assert sum(vals)==0
    assert sum(z*z for z in vals)==sum(a*a for a in ws)-sum(ws)**2/p
    for x,rr,D in product(range(p),rs,DS):
        if rr!=rs[DS.index(D)]:continue
        w=w0+d*x
        assert (w-d*B*D)%d==w0 and ((w-d*B*D)%p==0)==(x==rr)
        pts+=1
    cases+=1
assert F('.300185')/4+F('.0085')/2-F('.1700')/2==F('-.00570375')
S,X,L=F(37),F(401),F(7)
E,eta=F(850),F(6)
assert (X/S**3)*(E/eta)*(S**4/X)*L**2/(S*X*L**3)==E/(eta*X*L)
print(cases,pts,'exact parseval and signed physical-residue cases')
