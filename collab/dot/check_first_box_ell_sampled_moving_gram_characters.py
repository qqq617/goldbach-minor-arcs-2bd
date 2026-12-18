#!/usr/bin/env python3
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd

def trim(P):
    while P and P[-1]==0: P.pop()
    return P

def divmodpoly(A,B):
    A=trim(list(A)); B=list(B)
    U=[0]*max(0,len(A)-len(B)+1)
    assert B[-1]==1
    while len(A)>=len(B):
        s=len(A)-len(B); q=A[-1]; U[s]=q
        for i,b in enumerate(B): A[s+i]-=q*b
        trim(A)
    return tuple(trim(U)),tuple(A)

def ds(m):
    return [v for v in range(1,m+1) if m%v==0]

@lru_cache(None)
def cyc(m):
    A=tuple([-1]+[0]*(m-1)+[1])
    for d in ds(m):
        if d<m:
            A,R=divmodpoly(A,cyc(d)); assert not R
    return A

@lru_cache(None)
def units(c):
    return [(x,pow(x,-1,c)) for x in range(c) if gcd(x,c)==1]

def expr(c,y,z,step=1,amp=1):
    P=[0]*(c*step)
    for x,v in units(c):
        P[step*((y*x+z*v)%c)]+=amp
    return P

def eq(A,B,c):
    _,rem=divmodpoly([a-b for a,b in zip(A,B)],cyc(c))
    return not rem

def primes(m):
    return [p for p in ds(m) if p>1 and len(ds(p))==2]

c0=c1=c2=c3=0
for c in range(2,52):
    for y,z in product(range(c),repeat=2):
        d=gcd(c,gcd(y,z))
        M=c//d
        y0=y//d; z0=z//d
        S=expr(c,y,z)
        D=expr(M,y0,z0,d,len(units(c))//len(units(M)))
        assert eq(S,D,c); c0+=1
        e1=e2=1; zero=False
        for p in primes(M):
            if y0%p and z0%p: continue
            if M%(p*p)==0: zero=True; break
            assert (y0%p==0)!=(z0%p==0)
            if y0%p==0: e1*=p
            else: e2*=p
        if zero:
            assert eq(S,[0]*c,c); c1+=1; continue
        e=e1*e2; C=M//e
        G=expr(C,y0*pow(e,-1,C),z0*pow(e,-1,C),d*e,
               (len(units(c))//len(units(M)))*(-1)**len(primes(e)))
        assert eq(S,G,c); c2+=1

for d,e1,e2,R,n in product(range(1,10),range(1,6),range(1,6),
                           range(1,18),range(1,18)):
    if gcd(e1,e2)>1: continue
    a=gcd(R,d*e1); g=d*e1//a
    if (R*n)%(d*e1): continue
    assert n%g==0 and R*n//d==e1*(R//a)*(n//g)
    assert (gcd(R*n//d,e2)==1)==(gcd(R//a,e2)==1 and gcd(n//g,e2)==1)
    c3+=1

mx=-1
for z,s,q,b in product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),
                       map(Q,(".5624",".5625")),map(Q,("0",".0054"))):
    F=z+s-q
    H=z+s+q-1
    mx=max(mx,b+F+H-s)
assert mx==Q("-.114315")
print(c0,c1,c2,c3,mx)
