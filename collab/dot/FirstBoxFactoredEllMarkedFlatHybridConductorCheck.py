#!/usr/bin/env python3
"""Finite product multiplicity and exact exponent checks for the hybrid conductor estimates."""
from fractions import Fraction as F
from itertools import product
from math import gcd, sqrt

counts=[0]*4
primes=(11,13,17,19,23,29,31)
for c,x in product(range(-20,21),range(-19,20)):
    if not c or not x: continue
    by={}
    explicit={}
    for p,pp in product(primes,repeat=2):
        if p==pp or gcd(c,p*pp)!=1: continue
        n=p*pp
        a=(c*x+2*p)%23-11
        b=(c+3*x*pp)%29-14
        by.setdefault(n,[]).append(a*b)
        explicit[n]=explicit.get(n,0)+a*b
        counts[0]+=1
    assert all(len(v)<=2 for v in by.values())
    assert all(sum(v)==explicit[n] for n,v in by.items())
    assert sum(v*v for v in explicit.values())<=2*sum(u*u for v in by.values() for u in v)
    counts[1]+=len(by)

# Algebraic hybrid gain comparison for a finite selection of genuine
# corridor-scale tuples. All arithmetic except square roots is exact.
for S,W,K,K2,V in product((1000,3000,9000),(60,120,450),(20,30,50),(50,80,110),(1,3,9)):
    J=4
    if K2<K or V*S>W*K2*J: continue
    for f in range(1,8):
        for F0 in range(2,W//f+1):
            alpha=min(F(W,f*F0),F(V*F0,J))
            if F0*F0<=S*K2:
                lhs=(1+F(F0*F0,S))*alpha
                assert lhs<=2*W*sqrt(F(K2,S))+1e-9
                counts[2]+=1
            else:
                lhs=K2*alpha
                assert lhs<=W*sqrt(F(K2,S))+1e-9
                counts[3]+=1

mx={}
for z,s,q,b,g in product(*[(F(a),F(b)) for a,b in (
 ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
 ('0','.0054'),('0','.00275'))]):
    H=z+s+q-1
    Fp=z+s-q
    W=z-g
    vals={
       'spike h=r':-Fp/2+F(9,8)*s+(Fp-W)/4-s/16-F(3,4)*F('.3277'),
       'nonspike volume':-Fp/2+F(7,8)*s+H/8+(Fp-W)/4-F(3,4)*F('.2997'),
       'nonspike floor':-Fp/2+F(5,8)*s+H/8+(Fp-W)/4-F('.2997')/2,
       'nonspike aperture':F('.3670')-b-2*s,
       'two h primes absent':F('.3670')-2*s,
       'joint low conductor inequality':F('.3670')-W-s/2,
    }
    for key,t in vals.items(): mx[key]=max(mx.get(key,F(-20)),t)
expected={'spike h=r':'-.0055371875','nonspike volume':'-.0217425',
          'nonspike floor':'-.02186375','nonspike aperture':'-.232780',
          'two h primes absent':'-.232780','joint low conductor inequality':'-.070145'}
for key,val in expected.items(): assert mx[key]==F(val),(key,mx[key])
print("finite checks:",counts)
print("exact corner maxima:",{k:float(v) for k,v in mx.items()})
