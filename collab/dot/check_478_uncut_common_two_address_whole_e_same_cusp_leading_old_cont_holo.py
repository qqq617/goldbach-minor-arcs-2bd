#!/usr/bin/env python3
"""Exact second-spectrum old-level factors, true digit readback and exponent corners."""
from fractions import Fraction as F
from itertools import product
from math import prod

ps=(43,47,53,59) # r,s,t1,t2
B=ps[2]*ps[3]
C=ps[0]*ps[1]
L=B*C
S=max(ps)
h_cap=min(ps[0],ps[1])-1
H=range(-h_cap,h_cap+1)
Ell=range(-2*S,2*S+1)
sites={}
for h,ell in product(H,Ell):
    z=B*h+C*ell
    assert z not in sites
    sites[z]=(h,ell)
    for p in ps:
        if p in ps[:2]:
            assert (z%p==0)==(h==0)
        else:
            assert (z%p==0)==(ell%p==0)
    assert (z*pow(B,-1,C)-h)%C==0

ds=[prod(set(ps[i] for i in range(4) if mask>>i&1)) for mask in range(16)]
checks=0
for m in ds:
    q0=L//m
    if m==1: continue
    for v in ds:
        if m%v: continue
        N=F(L,7)
        T=3*F(L,S)
        assert F(v,m)*(1+N/(v*q0))==F(v,m)+N/L
        assert F(v,m)*(1+T/(v*q0))==F(v,m)+T/L
        if v!=1:
            counts=sum(1 for z in sites if z!=0 and z%v==0)
            assert counts<=8*len(H)+len(Ell)
        checks+=1

th=F(7,64)
old=[]
continuous=[]
holomorphic=[]
for s,g in product((147645,147655),(27200,28250)):
    assert s>2*g and s>g
    rel0=F(7*s-1000000-g,2)
    eold=rel0+1000000*th-F(s+g,2)-37000*(1-2*th)
    ec=rel0-7000
    eh=rel0-2*4000
    old.append(256*(1492+eold/2))
    continuous.append(256*(1492+ec/2))
    holomorphic.append(256*(1492+eh/2))
assert tuple(map(max,(old,continuous,holomorphic)))==(-100128,-105408,-233408)
assert all(x.denominator==1 and x<0 for x in old+continuous+holomorphic)
print(len(sites),"true digit pairs;", checks,"source/lift factors; exact native maxima",
      tuple(map(max,(old,continuous,holomorphic))),"/256000000.")
