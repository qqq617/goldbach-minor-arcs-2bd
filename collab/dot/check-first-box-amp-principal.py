#!/usr/bin/env python3
"""Conditional amplifier principal projectors and exact first-box margins."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def unit_group(p,j):
    Q=p**j
    phi=Q-Q//p
    for b in range(2,Q):
        if gcd(b,Q)!=1:
            continue
        d={}
        x=1
        while x not in d:
            d[x]=len(d)
            x=x*b%Q
        if len(d)==phi:
            return Q,phi,d
    raise AssertionError("noncyclic local model")


full=lift=0
for p in [3,5,7,11,13]:
    q,n,ds=unit_group(p,1)
    for x,i in ds.items():
        full+=1
        assert (x==1)==(i==0)
    for j in [1,2,3]:
        q,n,ds=unit_group(p,j+1)
        top=[k for k in range(n) if k%p]
        induced=[k for k in range(n) if k%p==0]
        assert len(induced)*p==n
        for x,i in ds.items():
            if (x-1)%(p**j):
                continue
            assert all(k*i%n==0 for k in induced)
            if x==1:
                assert all(k*i%n==0 for k in top)
            else:
                from collections import Counter
                a=Counter(k*i%n for k in top)
                assert set(a)==set(range(n//p,n,n//p)) and len(set(a.values()))==1
            lift+=1
print(full,"ordinary unit masks;",lift,"conditional lift-character masks")


a=F('.018')
rows=[]
for x,y,d,q in product(*(list(map(F,z.split())) for z in [
        '.14995 .15005','.25995 .26005','.199815 .20006','.5624 .5625'])):
    f=x+y+d-q
    h=2*q+f-1
    assert 2*a<f<F('.1336') and 3*a<F('.1336')
    assert q+f+a<F(2,3) and 8*a<y and 4*a<h
    assert F(7,25)*y+a<h and 23*a<9*(y-h)
    assert 3*a/2+y/4<2*q-1
    assert 4*q+5*f+2*y-3<a
    assert max(2*f+h-y-a,2*h+a-q,
               5*f/4+2*h-q+F(1,4)-y/2-a/4)<0
    rows.append(q+f+3*y/2-1+max(0,(1+f-a)/4-y))
un=max(rows)
ga=F('-.006875')
pn=un-2*a
full=ga+a
assert un==F('.000235') and pn==F('-.035765')
assert full==F('.011125') and (pn+full)/2==F('-.012320')
print(len(rows),"rational corners;",un,ga,pn,full,(pn+full)/2)
