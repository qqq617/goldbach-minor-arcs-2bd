#!/usr/bin/env python3
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, isqrt
C=(146161,147033,147325,499179,60769,147650)
ROWS=((0,0,185000,3,-238366),(12000,0,198000,3,-376046),
      (24000,0,205000,3,-286046),(28000,0,207000,3,-370046),
      (0,30000,204000,3,-520046),(18000,60000,227000,3,-610046),
      (28000,90000,264000,2,-264366),(24000,108000,276000,2,-396366),
      (0,90000,230000,3,-628046))
small=hol=hol_small=-10**12
for g,z,k,j,goal in ROWS:
    emax=-10**12
    for shift in product((-5,5),repeat=6):
        a,b,c,pi,eta,s=(x+y for x,y in zip(C,shift))
        nu,q=a+b+c,pi+eta
        f,h=nu-q+s,nu+q+s-10**6
        assert 4*f<4*s and g<=f
        e=384*(h+s-nu)+192*(k-g)+42*(f+2*s-k)+42_000_000//j
        e+=(192//j)*max(0,j*k-4*s)-150*z
        emax=max(emax,e)
        small=max(small,384*(h+s-nu+f)+42*(2*s-f)+21_000_000)
        hol=max(hol,h+2*s-nu-3200)
        hol_small=max(hol_small,2*(h-nu)+3*f)
    assert emax==goal and goal<0,(g,z,k,j,emax)
    print((g,z,k,j),emax)
assert (small,hol)==(-12519066,-277) and hol_small < 0

def divisors(n):
    return sorted({v for t in range(1,isqrt(n)+1) if n%t==0 for v in (t,n//t)})
def conv(A,B):
    C=defaultdict(Fraction)
    for m,n in product(A,B):
        for t in divisors(gcd(m,n)):
            C[m*n//(t*t)] += A[m]*B[n]
    return C

@lru_cache(None)
def lam(n):
    out=Fraction(1)
    p=2
    while p*p<=n:
        if n%p:
            p+=1
            continue
        a=0
        while n%p==0:
            n//=p
            a+=1
        t=Fraction(p+2,p+1)
        out *= sum(t**(a-2*i) for i in range(a+1))
        p+=1
    if n>1:
        t=Fraction(n+2,n+1)
        out *= t+1/t
    return out
def lin(A):
    return sum(a*lam(j) for j,a in A.items())

powers=0
for q,shift in product((15,21,35,77),range(7)):
    A={j:Fraction((j+shift)%5-2,j+shift+1) for j in range(1,15) if gcd(j,q)==1}
    B=A
    for k in range(2,5):
        B=conv(B,A)
        assert lin(B)==lin(A)**k
        assert all(gcd(n,q)==1 and n<=14**k for n in B)
        powers+=1
print("small K/G², holo relative cutoff, holo small K:",small,hol,hol_small)
print("finite signed Hecke powers:",powers)
