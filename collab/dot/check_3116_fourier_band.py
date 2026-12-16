#!/usr/bin/env python3
"""Finite audit of the 31.16 inverse-row Fourier convention and collision arithmetic."""
import cmath
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, pi, prod


def ep(n,q):
    return cmath.exp(2j*pi*(n%q)/q)


def close(a,b):
    assert abs(a-b)<1e-7,(a,b)


def check_fourier():
    n=0
    for u,r,A in ((11,23,2),(17,5*7,3),(19,5*11,7)):
        c=u*r
        good=[g for g in (1,2,3,4) if gcd(g,c)==1]
        for seed in range(6):
            B=[complex((z*z+seed)%11,(z+seed)%7) if gcd(z,c)==1 else 0j
               for z in range(c)]
            ph={l: ((l*l+seed)%5)/10 for l in range(-9,10)}
            direct=sum(w*B[(u*pow(g,-1,r)-l)%c] for g in good for l,w in ph.items())
            rhs=0j
            for k in range(c):
                bh=sum(v*ep(k*z,c) for z,v in enumerate(B))
                gh=sum(ep(-k*pow(g,-1,r),r) for g in good)
                lh=sum(w*ep(k*l,c) for l,w in ph.items())
                rhs+=bh*gh*lh/c
            close(direct,rhs)
            n+=1
    return n


def check_powerful():
    table=defaultdict(set)
    for gs in product((1,2,3,4),repeat=6):
        table[sum((F(1,g) for g in gs),F(0))].add(prod(gs))
    total=0
    for vals in table.values():
        for a,b in product(vals,repeat=2):
            for p in (2,3):
                assert (a*b)%p!=0 or (a*b)%(p*p)==0
            total+=1
    nz=0
    for gs in product((1,2,3,4),repeat=4):
        d=lcm(*gs)
        num=d//gs[0]+d//gs[1]-d//gs[2]-d//gs[3]
        for r in (5,7,11,35,55,77):
            if gcd(d,r)!=1: continue
            z=pow(gs[0],-1,r)+pow(gs[1],-1,r)-pow(gs[2],-1,r)-pow(gs[3],-1,r)
            assert (z*d-num)%r==0
            assert (z%r==0)==(num%r==0)
            nz+=int(num!=0)
    return len(table),total,nz


def check_cutoffs():
    gap=F(7584,10**6)/2
    x=F(5,12)*F(93,10000)-gap
    y=F(39,10000)-gap
    z=F(4,1000)-gap
    assert (x,y,z)==(F(83,10**6),F(108,10**6),F(208,10**6))
    return list(map(str,(x,y,z)))


if __name__=="__main__":
    print("inverse-coordinate Fourier identities:",check_fourier())
    print("rational collision classes, pairs, modular nonzero tests:",check_powerful())
    print("three exact power budgets:",check_cutoffs())

