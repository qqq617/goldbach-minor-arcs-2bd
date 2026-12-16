#!/usr/bin/env python3
"""Exact rational/cyclotomic checks for the long-W unit-y Ramanujan chart."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def mobius(n):
    j, sign = 2, 1
    while j*j<=n:
        if n%j==0:
            n//=j
            if n%j==0: return 0
            sign=-sign
        j+=1
    return -sign if n>1 else sign

def ramanujan(n,t):
    return sum(d*mobius(n//d) for d in divisors(n) if t%d==0)

def crt(u,m,v,y):
    if m==1: return v%u
    return (v + u*((y-v)*pow(u,-1,m)%m))%(u*m)

def rational_reduce(a,q,m):
    return a*pow(q,-1,m)%m if m>1 else 0

def center(u,weights,A,v):
    if v%u==0: return F(0)
    return sum(w for l,w in weights if (l*v-A)%u==0)-sum(w for l,w in weights)/F(u-1)

# Coefficients of e_u(j); beta/y summation done by exact
# Ramanujan integers. RHS d/y Fourier uses ordinary finite orthogonality.
rng=Random(840284)
count=0
for u,beta in product((5,7,11,13),(1,2,3,4,6,8,9,10,12,15,21,25,28,36)):
    if gcd(u,beta)>1: continue
    qs=[q for q in (1,4,5,7,11,13,17,19,23,35) if gcd(q,u*beta)==1]
    for _ in range(25):
        A=rng.randrange(1,u)
        ws=[(l,F(rng.randrange(1,9),7)) for l in rng.sample(range(1,u), min(u-1,4))]
        q,q2=rng.choice(qs),rng.choice(qs)
        a,a2=rng.randrange(-35,36),rng.randrange(-35,36)
        B,Q=a*q2-a2*q,q*q2
        lb=[F(0)]*u
        rb=[F(0)]*u
        cm=ramanujan(beta,rational_reduce(B,Q,beta))
        for v in range(u):
            k=rational_reduce(v*B,beta*Q,u)
            lb[k]+=center(u,ws,A,v)*cm
        for d in divisors(beta):
            b=beta//d
            # Applying CRT list and finite y' orthogonality is exact.
            for v in range(u):
                pwr=[]
                for y in range(d):
                    x=crt(u,d,v,y)
                    k=rational_reduce(x*B,Q,u*d)
                    ku=(k*pow(d,-1,u))%u
                    ky=(k*pow(u,-1,d))%d if d>1 else 0
                    assert ku==rational_reduce(v*B,d*Q,u)
                    pwr.append(ky)
                roots=d if len(set(pwr))==1 and pwr[0]==0 else 0
                assert roots==(d if B%d==0 else 0)
                rb[rational_reduce(v*B,d*Q,u)]+=mobius(b)*center(u,ws,A,b*v)*roots
        assert lb==rb
        assert center(u,ws,A,0)==0 and sum(center(u,ws,A,v) for v in range(u))==0
        count+=1
print("exact CRT, unit-y, and signed Ramanujan comparisons:",count)

# Check the marked-prime exclusion, including shared slots, with
# arbitrary signed coefficient values and at most one offending prime.
tag_count=0
for b in range(11,26):
    primes=[11,13,17,19,23]
    tags=[p for p in primes if b%p==0]
    assert len(tags)<=1
    for _ in range(40):
        left,right=[primes[i] for i in (0,1,2)],[primes[i] for i in (2,3,4)]
        L={(p,q):F(rng.randrange(-9,10),7) for p,q in product(left,right) if p!=q}
        R={(p,q):F(rng.randrange(-9,10),7) for p,q in product(right,left) if p!=q}
        z,z2=sum(L.values()),sum(R.values())
        zz=sum(v for (p,q),v in L.items() if gcd(b,p*q)==1)
        zz2=sum(v for (p,q),v in R.items() if gcd(b,p*q)==1)
        corr=0
        for t in tags:
            a=sum(v for slot,v in L.items() if t in slot)
            a2=sum(v for slot,v in R.items() if t in slot)
            corr+=-a*z2-z*a2+a*a2
        assert zz*zz2==z*z2+corr
        tag_count+=1
print("one marked prime/exclusion checks:",tag_count)

z, sig, qs = ((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),(F(".5624"),F(".5625")))
corners=list(product(z,sig,qs))
candidates=[]
for n,s,q in corners:
    p=q-s
    h=n+s+q-1
    d=F(".284")
    assert n<s and d+n<2*s
    candidates.append((d-n,p+s-2*n,2*h-s,d-n+2*h-s,p+s-2*n+2*h-s))
row=tuple(max(c[i] for c in candidates) for i in range(5))
assert row==(F("-.00595"),F("-.0174"),F(".005285"),F("-.000765"),F("-.012315"))
print("exact exponent maxima:",[float(t) for t in row])
