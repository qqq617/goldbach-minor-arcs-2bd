#!/usr/bin/env python3
"""Separate saturated-eta support and full original left unit mean."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

counts=[0]*7

def supported_part(eta,w):
    v=abs(eta)
    g=1
    while (d:=gcd(v,w))>1:
        v//=d
        g*=d
    return g

for m,w,eta,H,z in product((35,77),(4,8,9,12,17),range(-40,41),(1,2,3),(-9,1,5)):
    if not eta or gcd(m,w)>1 or gcd(eta*z*H,m)>1: continue
    B=eta*z
    g=supported_part(eta,w)
    u=eta//g
    bp=B//g
    assert gcd(u,w)==1 and B==g*bp and bp==u*z
    assert gcd(g,m)==1 and gcd(bp,m)==1
    c=H*z
    assert gcd(c,w)==gcd(H*bp,w)
    for v in (-7,0,1,6):
        assert (F(v*c*pow(m,-1,w),w)-F(v*H*bp*pow(m*u,-1,w),w)).denominator==1
        counts[0]+=1
    if eta<0: counts[1]+=1
    if gcd(eta,w)>1 and gcd(eta,w)!=g: counts[2]+=1

for m,w,bp,H,v,n,l in product((5,15,35),(4,8,9,11,13),(-7,2,17),(1,2),(-2,0,3),
                              (0,4,7,8,9,11,13,22),(0,1,2,5,7)):
    if gcd(m,w)>1 or gcd(bp*H,m)>1: continue
    us=[x for x in range(w) if gcd(x,w)==1]
    weights={x:len(us)*x*x-sum(y*y for y in us) for x in us}
    assert sum(weights.values())==0
    actual=Counter()
    # Geometric sum over a at m: exactly zero except on the following eta congruence.
    for eta in range(m*w):
        if gcd(eta,m*w)>1 or (-bp*pow(eta,-1,m)-l)%m: continue
        for x in us:
            t=(-n*eta + m*v*H*bp*x*pow(m*eta,-1,w))%(m*w)
            actual[t]+=weights[x]
    target=Counter()
    if gcd(l,m)==1:
        t1=n*bp*pow(w*l,-1,m)
        for u,x in product(us,repeat=2):
            t2=(v*H*bp*x*pow(u,-1,w)-n*u)*pow(m,-1,w)
            t=(w*t1+m*t2)%(m*w)
            target[t]+=weights[x]
    assert dict(sorted((k,v) for k,v in actual.items() if v))==dict(sorted((k,v) for k,v in target.items() if v))
    counts[3]+=1
    if n%w==0:
        assert all(c==0 for c in actual.values())
        counts[4]+=1
        if gcd(v*H*bp,w)>1: counts[5]+=1
        if gcd(v*H*bp,w)==1: counts[6]+=1
assert all(counts)
print("full-left finite support, signed splitting, linked and principal counts",counts)
