#!/usr/bin/env python3
"""Exact centered triple Parseval, short products, and normalized corners."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
def logs(p):
    for g in range(2,p):
        a=[pow(g,k,p) for k in range(p-1)]
        if len(set(a))==p-1:return {v:k for k,v in enumerate(a)}
    raise ValueError(p)
def main():
    psets=((41,43),(47,53),(59,61)); A={x*y*z:((x+y+z)%7-3)
                      for x,y,z in product(*psets)}
    assert len(A)==8
    np=ng=nb=0
    for d in (17,19,23,29,31,37):
        bucket=Counter()
        for P,b in A.items():
            assert gcd(P,d)==1
            bucket[P%d]+=b
        avg=F(sum(bucket.values()),d-1)
        E=sum((bucket[r]-avg)**2 for r in range(1,d))
        direct=sum(b*s*(F(int((P-Q)%d==0))-F(1,d-1))
                       for (P,b),(Q,s) in product(A.items(),repeat=2))
        assert E==direct
        nb+=1
        lg=logs(d)
        for v in range(1,d):
            for k in range(1,d-1):
                lhs=Counter((r*v%d,-k*lg[r]%(d-1)) for r in range(1,d))
                rhs=Counter((r,k*(lg[v]-lg[r])%(d-1)) for r in range(1,d))
                assert lhs==rhs
                ng+=1
        coef=Counter()
        for nu,c in product((-2,-1,1,2),(-3,-2,-1,1,2,3)):
            assert 2*abs(nu*c)<d
            coef[nu*c]+=nu+c+1
        assert len({z%d for z in coef})==len(coef)
        assert sum(v*v for v in coef.values())==sum(v*w for (a,v),(b,w) in product(coef.items(),repeat=2) if (a-b)%d==0)
        np+=len(coef)
    tags=((".29989",".300185"),(".28995",".29005"),(".5624",".5625"),(".2899",".2903"),
          ("0",".0085"),("0",".0054"),("0",".00275"))
    e0=e1=-1
    for s,z,q,B,h,b,g in product(*(tuple(map(F,t)) for t in tags)):
        f=z+s-q
        for k in (s/2,z+q+s-1):
            X0=k+b+s-B-h
            assert X0<=F('.16842')
            assert X0+f<=F('.196255')<z-g
            e0=max(e0,(s+k+h-B-z-f)/4)
            e1=max(e1,(s+k-B-z)/2)
    assert e0==F('-.03654125') and e1==F('-.063515')
    print('positive products, Gauss, buckets',np,ng,nb)
    print('corners',e0,e1)
if __name__=='__main__': main()
