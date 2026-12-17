#!/usr/bin/env python3
"""Exact finite checks for the smoothed pooled-W CRT extension."""
from fractions import Fraction as F
from itertools import product
from math import gcd

A=18480
RS=(47,53,59)
PS=(61,67,71,73)
DS=range(14,32)
LS=range(1,9)
GS=range(1,6)
US=range(16,46)

def inv(a,q):
    return pow(a,-1,q)

def crt(x,u,y,r):
    return (x+u*((y-x)*inv(u,r)%r))%(u*r)

genuine={(17,),(19,),(23,),(29,)}
# Nonunit d at u is allowed on added unit-ell rows.
unit=nonunit=composite=original=purer=0
buckets={}
for r,d,ell,g in product(RS,DS,LS,GS):
    u=d+g*ell
    if u not in US:
        continue
    c=u*r
    y=A*g*inv(d,r)%r
    if gcd(ell,u)==1:
        unit+=1
        x=crt(-A*inv(ell,u)%u,u,y,r)
        assert (d*x-A*g)%c==0
        assert gcd(x,c)==gcd(A,u) and x%r!=0
        if gcd(d,u)>1:
            composite+=1
        if (d,) in genuine:
            original+=1
            assert x==A*g*inv(d,c)%c
        t=gcd(A,u)
        if c//t>max(DS)*max(GS):
            k=(r,u,x)
            m=(F(g,d),gcd(d,g))
            assert u%m[1]==0
            if k in buckets:
                assert buckets[k][0]==m[0]
            buckets[k]=m
    else:
        nonunit+=1
        x=crt(0,u,y,r)
        assert x%u==0 and x%r
        xi=x//u
        assert xi%r==A*g*inv(u*d,r)%r
        for p,a in product(PS,(-3,1,2)):
            assert (a*x*inv(p,c))%c==u*((a*xi*inv(p,r))%r)
            purer+=1
assert unit and nonunit and composite and original and purer

# Two reduced-fraction fibers with different scaling do really occur.
r,u=47,40
p1=(18,2,11)
p2=(36,4,1)
ex=[]
for d,g,ell in (p1,p2):
    assert u==d+g*ell and gcd(ell,u)==1
    ex.append(crt(-A*inv(ell,u)%u,u,A*g*inv(d,r)%r,r))
assert ex[0]==ex[1] and gcd(*p1[:2])!=gcd(*p2[:2])

quadratic=0
for r,ell,h,j in product(RS,LS,range(-3,4),GS):
    if h==0 or j+h not in GS:
        continue
    for g,f in ((j,0),(j+h,h)):
        buckets={}
        for dp in DS:
            d,u=dp-f*ell,dp+j*ell
            if d<=0 or u>=r:
                continue
            xi=A*g*inv(u*d,r)%r
            buckets[xi]=buckets.get(xi,0)+1
        assert max(buckets.values(),default=0)<=2
        quadratic+=1

worst=max(s+q-1 for s,q in product((F(".29989"),F(".300185")),
                                   (F(".5624"),F(".5625"))))
assert worst==F("-.137315")
print(unit,nonunit,composite,original,purer,quadratic,worst)
