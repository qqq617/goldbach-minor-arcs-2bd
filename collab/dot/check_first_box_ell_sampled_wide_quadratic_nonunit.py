#!/usr/bin/env python3
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm

def ds(n):
    return [d for d in range(1,n+1) if n%d==0]

def phi(n):
    return sum(gcd(a,n)==1 for a in range(n))

def mob(n):
    ans=1
    for p in ds(n)[1:]:
        if len(ds(p))==2:
            if n%(p*p)==0: return 0
            ans=-ans
    return ans

def trim(A):
    while A and not A[-1]: A.pop()
    return A

def divmodpoly(A,B):
    A=trim(list(A)); U=[0]*max(0,len(A)-len(B)+1)
    while len(A)>=len(B):
        j=len(A)-len(B); q=A[-1]; U[j]=q
        for i,b in enumerate(B): A[i+j]-=q*b
        trim(A)
    return tuple(trim(U)),tuple(A)

@lru_cache(None)
def cyc(n):
    A=tuple([-1]+[0]*(n-1)+[1])
    for d in ds(n):
        if d<n:
            A,R=divmodpoly(A,cyc(d)); assert not R
    return A

def leg(x,p):
    x%=p
    if x==0: return 0
    return 1 if pow(x,(p-1)//2,p)==1 else -1

gauss=overlap=0
for p in (3,5,7,11):
    for s in range(1,14):
        c=p*s
        cp=cyc(c)
        for y in range(0,2*c):
            lhs=[0]*c; rhs=[0]*c
            for u in range(c):
                if gcd(u,c)==1: lhs[u*y%c]+=leg(u,p)
            for g in ds(s):
                if y%g: continue
                b=g*mob(s//g)*leg(s//g,p)*leg(y//g,p)
                for a in range(p): rhs[a*s%c]+=b*leg(a,p)
            assert not divmodpoly([x-y for x,y in zip(lhs,rhs)],cp)[1]
            gauss+=1
            if gcd(p,s)>1: overlap+=1

ph=neg=0
for w,s in product(range(1,30),repeat=2):
    d=gcd(w,s)
    assert F(phi(w*s),phi(w)*phi(s))==F(d,phi(d))
    ph+=1
for h in range(1,50):
    prim=[p for p in (3,5,7,11,13,17,19,23,29) if gcd(p,h)==1]
    if prim:
        assert all(leg(-(h*h),p)==(-1 if p%4==3 else 1) for p in prim)
        neg+=len(prim)

worst=-1
for z,s,q in product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),
                    map(F,(".5624",".5625"))):
    h=z+s+q-1
    worst=max(worst,2*h-z-F(".084")/4)
assert worst==F("-.00558")
print(gauss,overlap,ph,neg,worst)
