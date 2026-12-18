#!/usr/bin/env python3
"""Signed translated carrier, orbit multiplicity, shared Parseval and exact corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd

counts=[0]*9
for c,p,X,Y,x0,k in product((-23,-12,-5,-1,1,5,12,23),
                             (29,31,37),(500,900),(-3,2),
                             range(-8,9),(-7,-1,1,5)):
    C=abs(c)
    if gcd(c,p)>1 or gcd(x0,C)>1 or (C==1 and x0): continue
    t=F(Y,3)
    inv_c=pow(c,-1,p)
    inv_p=pow(p,-1,C) if C>1 else 0
    # Both expressions have exactly the same real t phase and differ by an integer.
    recip=-F(k*x0*inv_p,c)+F(k*X*t,p*c)
    original=F(k*x0*inv_c,p)+F(k*(X*t-x0),p*c)
    assert (recip-original).denominator==1
    centre=F(X*t-x0,c)
    for n in range(-4,5):
        j=x0*inv_c-p*n
        assert (x0-j*c)%p==0
        assert j+centre==x0*inv_c+F(X*t-x0,c)-p*n
        if C>1:
            assert x0-j*c!=0
            counts[0]+=1
        elif j==0:
            assert abs(centre)>F(p,8)
            counts[1]+=1
    counts[2]+=1

# Count actual distinct signed lifts with product equality, including c=1.
for c,r,rp,p,U in product((-41,-12,-3,-1,1,3,12,41),(5,7),(11,13),(17,19),(14,38)):
    C=abs(c)
    if gcd(c,r*rp*p)>1: continue
    for spike in (False,True):
        d=p if spike else 1
        bags={}
        for a1 in range(-(U//d),U//d+1):
            a=d*a1
            if not a or gcd(a,c)>1: continue
            x=r*a
            bags.setdefault(x%C,[]).append((a1,x))
        for x0,rows in bags.items():
            assert len(rows)<=1+2*U//(d*C)
            for (a,x),(b,y) in product(rows,repeat=2):
                assert (a-b)%C==0
                if x!=y:
                    counts[3+spike]+=1
                    if C==1: counts[5]+=1

# Exact Parseval for the two spectator polynomials on one common t-circle:
# convolution in their actual joint frequencies, not two independent periods.
for m,u,v in product((17,19,23),((0,3,5),(1,7,8)),((0,4,6),(4,9,14))):
    a=((u[0],2),(u[1],-3),(u[2],5))
    b=((v[0],-7),(v[1],1),(v[2],3))
    joint=[(h+j,x*y) for (h,x),(j,y) in product(a,b)]
    coef=[0]*m
    for h,x in joint: coef[h%m]+=x
    pairs=sum(x*y for (h,x),(j,y) in product(joint,repeat=2) if (h-j)%m==0)
    assert pairs==sum(x*x for x in coef)
    counts[6]+=1

# Exact fourth powers (monotonic in both real dyad ratios).
vals=tuple(map(F,('.001','.01','.10','.50','1')))
for sz0,sz1,cz0,cz1,K in product(vals,vals,vals,vals,(F(3),F(7))):
    if sz0>sz1 or cz0>cz1: continue
    def off(s,z): return s*s*z*(z+s)
    def diag(s,z): return s*z*(z+s)*(z+s/K)
    assert off(sz0,cz0)<=off(sz1,cz1)
    assert diag(sz0,cz0)<=diag(sz1,cz1)
    counts[7]+=1

mx={}
for z,s,q in product(*[(F(a),F(b)) for a,b in (
     ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'))]):
    B=F('.2899')
    off=q/4+s-3*z/4-3*B/4
    diag=3*q/4+s-F(1,2)-3*B/4
    unshifted=F('.0460')
    x_short=F('.0410')
    out={'C off':off-unshifted/4,'C diag':diag-unshifted/2,
       'U off':off-x_short/2,'U diag':diag-x_short/4,
       'Kz_C least':s/2-unshifted}
    for k,v in out.items():
        if k=='Kz_C least': mx[k]=min(mx.get(k,F(30)),v)
        else: mx[k]=max(mx.get(k,F(-30)),v)
    counts[8]+=1
expected={'C off':'-.0055775','C diag':'-.018365','U off':'-.0145775',
          'U diag':'-.005615','Kz_C least':'.103945'}
for k,v in expected.items(): assert mx[k]==F(v),(k,mx[k],F(v))
assert all(counts)
print("finite checks",counts)
print("exact corners",{k:float(v) for k,v in mx.items()})
