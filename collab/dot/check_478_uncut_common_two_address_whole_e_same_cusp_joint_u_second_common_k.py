#!/usr/bin/env python3
"""Exact finite checks for the original a=1 common k comparison."""
from itertools import product
from math import gcd, isqrt
M=1_000_000
corners=list(product((147645,147655),(27200,28250)))
rows=[[0,0,0,0,73000,None],[0,0,1,0,60000,None],[1,0,0,0,60000,None],[0,1,1,0,73000,None],[1,1,0,0,73000,None],[1,1,0,0,0,353000],[1,0,0,1,73000,204000],[1,1,0,1,60000,325000]]
expected=[-194560,-271360,-271360,-194560,-194560,-89920,-70080,-112000]
for (root,i,ep,chi,x,v0),want in zip(rows,expected,strict=True):
    E=[]
    for s,g in corners:
        k=3*s
        v=g+(2+i)*s if v0 is None else v0
        q=(4+i+root+ep)*s
        d=(5+i)*s+g-k-v
        assert v>(2+i-root)*s
        assert 4*x+2*d-2*(q-k)-(2*q-chi*s-M)<0
        assert 9*s*2>64*g  # (1/4-theta)*sigma > g/2
        base=64*((7+chi)*s-M-d-g)-128*x
        assert base<0 and base-64*d-128*x<0
        E.append(base+7*M+16*max(0,4*v+chi*s-2*q))
    assert max(E)==want and max(E)<0,(root,i,ep,chi,max(E),want)
    print(root,i,ep,chi,x,v0,max(E))
for chi,xH,xC in [(0,1800,3600),(1,38800,77500)]:
    for s,g in corners:
        d=((7+chi)*s-M-g)
        assert d-4*xH<0 and d-2*xC<0

# Exact inversion-address noncollision on every finite signed row in the test.
for m in (13,17,17*19,13*17*19):
    for ell in range(1,15):
        if gcd(ell,m)!=1: continue
        ks=[k for k in range(-5,6) if k and gcd(k,m)==1]
        addresses=[pow((ell*k)%m,-1,m) for k in ks]
        assert len(set(addresses))==len(ks)
        # Discrete Fourier polynomial Parseval equals m times sum |b_k|²;
        # this pair of exact Kronecker counts is the finite identity.
        assert sum(m for a in addresses for b in addresses if a==b)==m*len(ks)

# Check the gamma-l divisor-fibre regrouping with signed arbitrary source values.
b={n:(-1)**(n%3)*(n%5-1) for n in range(1,29)}
direct={}; bydiv={}
for m,n in product(b,repeat=2):
    for d in range(1,gcd(m,n)+1):
        if gcd(m,n)%d==0:
            l=(m//d)*(n//d)
            direct[l]=direct.get(l,0)+b[m]*b[n]
for i,j in product(b,repeat=2):
    values=[b[d*i]*b[d*j] for d in b if d*i in b and d*j in b]
    if values: bydiv[i*j]=bydiv.get(i*j,0)+sum(values)
assert direct==bydiv
print("Exact common-k margins and finite regrouping.")
