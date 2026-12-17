#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
def phi(n):return sum(gcd(n,a)==1 for a in range(1,n+1))

# Exact combined unit-labelled true / mixed / center averages before restricting ell.
checks=0
for ell,p,r,u,d,A in product([3,5,7],[11,13],[11,13],[17,19],[17,19,23],[2,4]):
    L=ell*lcm(p,r); j=ell*gcd(p,r)
    true=ml=mr=dc=0
    for m in range(L):
        if gcd(m,ell)!=1:continue
        b0=A*pow(m,-1,ell)%ell
        hit1=(u%ell==b0 and (m*u-A)%(ell*p)==0)
        hit2=(d%ell==b0 and (m*d-A)%(ell*r)==0)
        c1=gcd(m,p)==1;c2=gcd(m,r)==1
        true+=hit1 and hit2
        ml+=hit1 and c2
        mr+=hit2 and c1
        dc+=c1 and c2
        if p==r and hit1 and hit2:
            assert u==d and m%r
    assert F(true,L)==F(int((u-d)%j==0),L)
    assert F(ml,L*phi(ell*r))==F(1,L*phi(j))
    assert F(mr,L*phi(ell*p))==F(1,L*phi(j))
    assert F(dc,L*phi(ell*p)*phi(ell*r))==F(1,L*phi(j))
    assert F(true,L)-F(ml,L*phi(ell*r))-F(mr,L*phi(ell*p))+F(dc,L*phi(ell*p)*phi(ell*r))==F(int((u-d)%j==0),L)-F(1,L*phi(j))
    checks+=1
corners=list(product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))))
assert max(n+q-1 for n,s,q in corners)==F('-.14745')
assert max(s-F('.199815') for n,s,q in corners)==F('.100370')
print(checks,'exact complete period/center checks on actual ell masks; Fourier and dyadic corners pass.')
