#!/usr/bin/env python3
"""Exact arithmetic tests for the true full AP-principal #478 long slices."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm

def primes(n):
    d=2
    while d*d<=n:
        if n%d==0:
            j=0
            while n%d==0:
                n//=d; j+=1
            yield d,j
        d+=1
    if n>1: yield n,1

def mu(n):
    ps=list(primes(n))
    return 0 if any(e>1 for _,e in ps) else (-1)**len(ps)

def phi(n):
    out=n
    for p,_ in primes(n): out=out//p*(p-1)
    return out

def divs(n):
    L=[1]
    for p,e in primes(n): L=[d*p**f for d in L for f in range(e+1)]
    return L

def primitive_g_root(g):
    P=g+1
    while list(primes(P))!=[(P,1)]: P+=g
    roots=(x for x in range(1,P) if pow(x,g,P)==1)
    for w in roots:
        if all(pow(w,g//p,P)!=1 for p,_ in primes(g)): return P,w
    raise AssertionError(g)

c_count=0
for g in range(1,97):
    P,w=primitive_g_root(g)   # exact verification of sums of g-th roots
    for k in range(-2*g,2*g+1):
        k0=gcd(g,k)
        via_div=sum(b*mu(g//b) for b in divs(k0))
        direct=sum(pow(w,(k*x)%g,P) for x in range(g) if gcd(x,g)==1)%P
        assert direct==via_div%P
        assert Q(via_div,phi(g))==Q(mu(g//k0),phi(g//k0))
        c_count+=1

ap_count=0
for G,a in product(range(1,28),range(1,37)):
    gs=[g for g in range(G,2*G) if g%a==0]
    W=lambda g:Q((-1)**g,1+g%7)
    A={b:sum((Q(b*mu(g//b),g*phi(g))*W(g)
              for g in gs if g%b==0),Q(0)) for b in range(1,2*G)}
    for k in range(1,3*G):
        direct=sum((Q(mu(g//gcd(g,k)),g*phi(g//gcd(g,k)))*W(g)
                    for g in gs),Q(0))
        assert sum((A.get(b,Q(0)) for b in divs(k)),Q(0))==direct
        ap_count+=1
    for b in A:
        assert [g for g in gs if g%b==0]==[g for g in range(G,2*G) if g%lcm(a,b)==0]

from functools import lru_cache
@lru_cache(None)
def lam(C,n):
    ans=1
    for p,e in primes(n):
        x=(p%7)-3
        v,w=1,x
        for _ in range(2,e+1):
            v,w=w,x*w-(C%p!=0)*v
        ans*=w
    return ans
he=0
for C,x,y in product((1,2,3,4,6,12,17,28,42),range(1,25),range(1,25)):
    m=0
    for v in divs(gcd(x,y)):
        if gcd(v,C)==1: m+=lam(C,x*y//(v*v))
    assert lam(C,x)*lam(C,y)==m
    for r in divs(gcd(C,x*y)):
        t=gcd(r,x)
        assert (x*y)%r==0 and y%(r//t)==0
        assert (x*y)//r==(x//t)*(y//(r//t))
    he+=1

base=[146161,147033,147325,499179,60769,147650]
den=10**6
eps=Q(7,64)
maxima={}
def check(key,e):
    maxima[key]=max(e,maxima.get(key,Q(-100)))

for signs in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=[Q(x+i,den) for x,i in zip(base,signs)]
    n=a+b+c; q=pi+eta; f=n-q+s; h=n+q+s-1; r=2*s-h
    for spec,y,cut in (('Maaß',Q(130000,den),Q(0)),
                       ('Holomorphic',Q(116000,den),Q(200000,den))):
        for g in (Q(0),f):
            baseline=h+2*s-n-g/2+eps*f+(Q(1,2)-eps)*(y-r)
            check(spec,baseline+max(0,g+y-s+eps*cut))
            check(spec+' moving mark',baseline-s/2+max(0,(g+y-s)/2))
            check(spec+' L0/U after switch',g+y-2*s+2*eps*cut)
            if cut: check('Holomorphic original below cutoff',g+y-(1-2*eps)*cut)
        check('Old beta complete-period gap',f-Q(43000,den))
assert maxima['Maaß']*64*den==-44386
assert maxima['Holomorphic']*64*den==-116914
assert maxima['Maaß moving mark']*64*den==-4769346
assert maxima['Holomorphic moving mark']*64*den==-5119346
assert maxima['Maaß L0/U after switch']*64*den==-8771136
assert maxima['Holomorphic L0/U after switch']*64*den==-6867136
assert maxima['Holomorphic original below cutoff']*64*den==-767936
assert maxima['Old beta complete-period gap']==Q(-14749,den)
print("exact checks:", c_count, "finite-field Ramanujan sums;",
      ap_count,"summed AP projections;",he,"Hecke/Mobius local joins; 64 corners")
for key,val in maxima.items():
    print(key, val, f"{float(val):.10f}")
