#!/usr/bin/env python3
"""Finite canonical-return tests and exact criterion corners, not spectral proofs."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from functools import lru_cache


@lru_cache(None)
def pf(n):
    assert n >= 1
    out = []
    i = 2
    while i*i <= n:
        e = 0
        while n % i == 0:
            n //= i
            e += 1
        if e:
            out.append((i, e))
        i += 1
    if n > 1:
        out.append((n, 1))
    return tuple(out)


@lru_cache(None)
def divs(n):
    out = []
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            out.append(d)
            if d*d != n:
                out.append(n//d)
    return tuple(sorted(out))


def primes(n):
    return [p for p,_ in pf(n)]


def gp(n, sentinel=0):
    return max(primes(n), default=sentinel)


def lp(n, sentinel=10**9):
    return min(primes(n), default=sentinel)


def sf(n):
    return all(e==1 for _,e in pf(n))


def mu(n):
    return (-1)**len(pf(n)) if sf(n) else 0


def addvec(dst, vec, mult):
    for p,e in vec:
        dst[p] = dst.get(p,0) + e*mult


def scaled(x,e):
    return {p:d*e for p,d in pf(x) if e*d}


short = 0
for X in range(2, 1701):
    for a in divs(X):
        if a >= 13:
            continue
        w = scaled(X//a, mu(a))
        # Both cutoffs 13 exceed every divisor of the grouped short a.
        for d in divs(a):
            fac = pf(d)
            if len(fac)==1:
                p = fac[0][0]
                addvec(w, [(p,1)], -mu(a//d))
        assert {p:e for p,e in w.items() if e} == scaled(X, mu(a))
        short += 1
print(short,"symbolic net-Vaughan coefficient checks")


cats=[0,0,0]
for lo,hi in product([5,8,13], [29,37,47]):
    for n in range(lo, hi**2):
        if not sf(n):
            continue
        ps=primes(n)
        mid=[p for p in ps if lo<=p<=hi]
        if mid:
            actual=(0,mid[0])
        else:
            d=1
            for p in ps:
                if p>=lo or d>=lo:
                    break
                d *= p
            actual=(1,d) if d>=lo else (2,d)
        found=[]
        for d in divs(n):
            f=n//d
            if pf(d)==((d,1),) and lo<=d<=hi:
                if d < min((p for p in primes(f) if lo<=p<=hi), default=10**9):
                    found.append((0,d))
            if not mid and d>=lo and gp(d)<lo and d//gp(d)<lo and gp(d)<lp(f):
                assert d<lo**2
                found.append((1,d))
            if not mid and d<lo and gp(d)<lo and pf(f)==((f,1),) and f>hi:
                found.append((2,d))
        assert found==[actual], (n,lo,hi,found,actual)
        cats[actual[0]] += 1
print(cats,"unique canonical factored reconstructions")


recomb=restored=0
for big,lo in product([53,79,101], [11,13,19]):
    for K in range(1, min(lo,17)):
        X=big*K
        aa=[a for a in divs(X) if a<19]
        assert aa==list(divs(K))
        for cmax in [1,2,3]:
            pieces=[0,0]
            for a in aa:
                n=X//a
                c=r=1
                for p,e in pf(n):
                    c *= p**(e//2)
                    r *= p**(e%2)
                assert c*c*r==n and sf(r)
                assert r%big==0 and r//big<lo
                assert a*c*c*(r//big)==K
                pieces[c>cmax] += mu(a)
                restored += c>cmax
            assert sum(pieces)==(K==1)
            recomb += 1
print(recomb,"physical-K recombinations;",restored,"restored records")


axes=[['.14995','.15005'],['.25995','.26005'],['.5624','.5625'],
      ['.199815','.20006'],['.00030','.00611']]
vals=[]
for x,y,q,rho,w in product(*(list(map(F,B)) for B in axes)):
    f=x+y+rho-q-w
    h=2*q+f-1
    a=F('.018')
    lam=F('.1435')
    assert F('.529') <= q <= F('.5625') and x-w>=lam and y>=lam
    assert q+f+F(3,2)*y-1==x+F(5,2)*y+rho-1-w
    vals.append((2*a-f,f-lam,3*a-lam,q+f+a-F(2,3),
        8*a-y,4*a-h,F(7,25)*y+a-h,23*a-9*(y-h),
        F(3,2)*a+y/4-(2*q-1), 2*f+h-y-a,2*h+a-q,
        5*f/4+2*h-q+F(1,4)-y/2-a/4,q+f+3*y/2-1,
        4*q+5*f+2*y-3-a))
mx=list(map(max, zip(*vals)))
assert min(F('.14995')-F(w) for w in axes[-1])==F('.143840')
assert mx==list(map(F, ['-.005105','-.096040','-.089500','-5821/150000',
    '-.115950','-.094005','-.075219','-.375210','-.0327875',
    '-.010870','-.199780','-.043080','-.000065','-.011000']))
print(len(vals),"correlated rational corners;",mx)
