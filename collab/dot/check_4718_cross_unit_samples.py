#!/usr/bin/env python3
"""Exact cross-unit Gram IE, true sample support, and endpoint margins."""
from collections import defaultdict
from fractions import Fraction as Fr
from itertools import product
from math import gcd


def verify():
    moduli={}
    tables={}
    Xs={}
    records=0
    U,V,R=[17,19,23,29], [31,37,41,43], [3,5,7,11]
    for u,v,p in product(U,V,R):
        r=v*p;c=u*r
        assert c not in moduli
        moduli[c]=(u,r,v,p)
        dd=defaultdict(Fr); seen=set()
        for d in [13,17,19,23]:
            if d>=u or gcd(d,c)>1: continue
            for g in [1,2]:
                if (u-d)%g: continue
                assert gcd(g,c)==1 and not c%d==0
                X=(2*g*pow(d,-1,c))%c
                assert X not in seen
                seen.add(X)
                dd[d]+=Fr((-1)**(X+g)*(1+X%7), 1+d%5)
                records+=1
        tables[c]=dict(dd)
        Xs[c]=seen
    direct=Fr(0); opposite=Fr(0); links=0
    for c,cc in product(moduli,repeat=2):
        u,r,_,_=moduli[c]
        uu,rr,_,_=moduli[cc]
        for d,dd in product(tables[c],tables[cc]):
            if gcd(c,cc)>1: continue
            assert not (d==uu and dd==u)
            assert (gcd(d,cc)*gcd(dd,c)>1)==(d==uu or dd==u)
            z=tables[c][d]*tables[cc][dd]
            if d==uu: direct+=z;links+=1
            if dd==u: opposite+=z
    A=defaultdict(Fr);B=defaultdict(Fr)
    mu={}
    for c,(u,r,v,p) in moduli.items():
        for b,s in [(1,1),(v,-1),(p,-1),(r,1)]:
            assert b not in mu or mu[b]==s
            mu[b]=s
            for d,z in tables[c].items():
                assert gcd(d,c)==1
                A[d,b]+=z
            B[u,b]+=sum(tables[c].values())
    via=sum(mu[b]*z*B[d,b] for (d,b),z in A.items())
    assert via==direct==opposite and links>0 and direct!=0
    return records,links,len(A),len(B)


def corners():
    vals=[]
    for y,p,e,d,j in product([266975,267177],[498325,498527],[61649,61851],
                               [211499,215501],[0,1965]):
        q=p+e; s=q-d-j; h=y+s+q-1000000
        vals.append((2*h-s,3*s+h-2*(y+s),-y))
    m=max(x[0] for x in vals)
    half=Fr(max(max(x[1],x[2]) for x in vals),2)
    assert m==3989 and half==Fr(-8839,2)
    assert -half-m==Fr(861,2)
    return len(vals)


if __name__=='__main__':
    print(f"{verify()} true samples, exact cross-links, grouping sizes / {corners()} corner margins")

