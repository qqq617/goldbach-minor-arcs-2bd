#!/usr/bin/env python3
"""Finite signs, composite p tags, and the genuine restricted Ramanujan axis."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd

def divs(n):
    return [d for d in range(1,n+1) if n%d==0]

def mu(n):
    sign=1
    q=2
    while q*q<=n:
        if n%q==0:
            n//=q
            if n%q==0:
                return 0
            sign=-sign
        q+=1
    return -sign if n>1 else sign

tests=axes=tagged=0
for d,p,g,ell,A in product((5,7),(15,16,21,25,27,35),(1,-1,2,-3),range(1,8),(2,11)):
    q=d*p
    if gcd(d,p)>1 or gcd(g,q)>1 or gcd(A,q)>1:
        continue
    a=d*pow(g,-1,p)
    u=d+ell*g
    if u<=0 or gcd(u,q)!=1:
        continue
    assert (g*(ell+a)-u)%q==0
    r,rp=41,43
    B=-2*rp-3*r
    R=r*rp
    C=-A*B*pow(R,-1,q)
    raw=Q(A*g*B*pow(q,-1,u*R),u*R)
    flip=Q(C*pow(ell+a,-1,q),q)+Q(A*g*B,u*R*q)
    assert (raw-flip).denominator==1
    for delta in divs(p):
        assert gcd(a,delta)==1
        if ell%delta==0:
            assert (ell+a-a)%delta==0
            tagged+=1
        for nu in (-p//delta,0,p//delta,2*p//delta):
            N=nu*pow(d,-1,p)
            Cp=C*pow(d,-1,p)
            xs=[x for x in range(p) if gcd(x,p)==1 and (x-a)%delta==0]
            raw_exps=Counter((N*x+Cp*pow(x,-1,p))%p for x in xs)
            expected=Counter()
            for y in range(p):
                if (y-pow(a,-1,delta))%delta!=0:
                    continue
                for e in divs(gcd(y,p)):
                    expected[(N*a+Cp*y)%p]+=mu(e)
            assert +expected==raw_exps
            axes+=1
    tests+=1
corners=list(product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),map(Q,(".5624",".5625"))))
assert max(z+Q("3.5")*s+q-2 for z,s,q in corners)==-Q(".0968025")
assert max(Q(".10")+Q("2.5")*z+2*s+q-2 for z,s,q in corners)==-Q(".012005")
assert tests and axes and tagged
print(tests,"signed pole/CRT cases;",axes,"restricted Ramanujan phase cases;",tagged,"actual divisor tags")
