#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product
from math import gcd

nphase=0
norigin=0
for u,r,l,A in product((19,20,21,24,25,28,31),(37,41,43),range(1,8),(83,88,96,100,114,120)):
    if gcd(u*l,r)!=1 or gcd(l,u)!=1 or A%r==0:continue
    D=[]
    for g in range(1,7):
        d=u-l*g
        if d not in (11,13,17,19,23,29,31) or d<=max(g,l):continue
        assert gcd(d,u*r)==1
        c=u*r
        x=A*g*pow(d,-1,c)%c
        assert x%u==(-A*pow(l,-1,u))%u
        D.append((g,d,x))
    for t in range(r):
        zeros=sum((x+u*t)%c==0 for g,d,x in D) if D else 0
        assert zeros<=1 and (A%u==0 or zeros==0)
        norigin+=1
        for g,d,x in D:
            p=47
            assert gcd(p,u*r)==1
            for a in (-3,-1,1,3):
                nu=a*pow(p,-1,r)%r
                z=Q((a*x*pow(p,-1,c))%c,c)+Q(t*nu,r)
                zz=Q((a*(x+u*t)*pow(p,-1,c))%c,c)
                assert (z-zz).denominator==1
                nphase+=1

# For a fixed band, Fourier inversion in Z/rZ, with root-of-unity
# sums represented exactly by their coefficient counts.
nband=0
for r,M in ((11,1),(13,2),(17,3),(19,5)):
    band=tuple(i for i in range(r) if min(i,r-i)<=M)
    for nu,nup in product(range(r),repeat=2):
        counts=[0]*r
        for mu,t in product(band,range(r)):
            counts[t*(nu-nup-mu)%r]+=1
        target=int((nu-nup)%r in band)
        assert len(set((counts[0]-target*r,*counts[1:])))==1
        nband+=1

# Same-right bands stay functions only of fixed p,r,a,b:
# in particular every equal digit has mu=0.
ninter=0
for r,p,a,b in product((37,41,43),(47,53,59),(-7,-3,1,6),(-7,-3,1,6)):
    nu=a*pow(p,-1,r)%r
    nup=b*pow(p,-1,r)%r
    assert (nu-nup)%r==(a-b)*pow(p,-1,r)%r
    assert ((nu-nup)%r==0)==(a==b)
    ninter+=1

boxes=tuple(product((Q('.28995'),Q('.29005')),
                    (Q('.29989'),Q('.300185')),
                    (Q('.5624'),Q('.5625'))))
h=lambda z,s,q:z+s+q-1
assert max(Q('.131')+h(z,s,q)-s+Q('.016') for z,s,q in boxes)==Q('-.000450')
assert max(4*q-z-2 for z,s,q in boxes)==Q('-.03995')
assert Q('-.002605')/2==Q('-.0013025')
print(nphase,'exact modulation identities;',norigin,'origin multiplicity checks;',
      nband,'band inversions;',ninter,'same-right intersections;',
      len(boxes),'exact corners')
