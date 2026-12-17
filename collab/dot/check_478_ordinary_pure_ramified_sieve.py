#!/usr/bin/env python3
from itertools import product
from math import gcd
from random import Random
rng=Random(52)

def val(n,l):
    f=0
    while n%l==0:n//=l;f+=1
    return f

def gate(l,e,target):
    if e==0:return [(1,1,1,1,target)]
    # Divide bottom row, divide target column, subtract the intersection.
    c0,c1=(l,1) if target==0 else (1,l)
    return [(1,l,1,1,None),(1,1,c0,c1,None)]+[
        (-mu,u,c0*v,c1*w,o) for mu,u,v,w,o in gate(l,e-1,1-target)]

def gets(M,l,terms,n):
    a,b,c,d=M
    out=0
    for mu,l2,r1,r2,o in terms:
        if a%r1 or b%r2 or c%(l2*r1) or d%(l2*r2):continue
        aa,bb,cc,dd=a//r1,b//r2,c//(l2*r1),d//(l2*r2)
        D=l2*r1*r2
        assert aa*dd-bb*cc==n//D and n%D==0
        if o is not None:
            assert gcd(l,n//D)==1
            if (cc,dd)[o]%l:continue
        out+=mu
    return out

counts=0
for M in product(range(-7,8),repeat=4):
    a,b,c,d=M
    n=a*d-b*c
    if n<=0:continue
    for l in (2,3,5,7):
        if n%l:continue
        e=val(n,l)
        for o in (0,1):
            terms=gate(l,e,o)
            assert len(terms)==2*e+1
            assert gets(M,l,terms,n)==int((c,d)[o]%l==0)
            counts+=1
        assert gets(M,l,[(1,l,1,1,None)],n)==int(c%l==d%l==0)

# Verify the signed reciprocal chart and artificial q1-local pin without
# ever evaluating a modular inverse at the made-up q1 nonunit points.
pinned=0
for _ in range(60000):
    r,s,rp,t=rng.sample((5,7,11,13,17,19),4)
    w,ell,q1,B,h,d,E,g=[rng.randrange(-20,21) for j in range(8)]
    if B<=0 or d<=0 or E<=0 or g<=0:continue
    A=w*B-q1*ell
    if gcd(A*d*E*g,r*s*rp*t)!=1 or not A or h==0:continue
    eps=rng.choice((-1,1))
    W=d*E
    u=B-g*W*q1
    left_r=h*(ell-g*W*w)-eps*W*u
    left_s=h*ell-eps*W*B
    if q1%r==0 and left_r%r==0:
        assert B%r and (ell-g*W*w)%r and h%r
        pinned+=1
    if q1%s==0 and left_s%s==0:
        assert B%s and ell%s and h%s
        pinned+=1
    if True:  # neutral carriers are precisely bottom entries
        assert (u%rp==0)==((B+d*E*q1*(-g))%rp==0)
        if u%rp==0:assert (q1%rp and B%rp)
        if B%t==0:assert q1%t
assert counts>50_000 and pinned>0,(counts,pinned)
print(counts,pinned)
