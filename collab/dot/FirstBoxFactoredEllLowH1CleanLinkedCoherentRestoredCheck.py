#!/usr/bin/env python3
"""Coherent restored-zero arithmetic: actual active product and short k cases."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, prod

def ds(n): return [a for a in range(1,n+1) if n%a==0]

def mo(n):
    sign=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            sign=-sign
        p+=1
    return -sign if n>1 else sign

def ram(d,n): return sum(a*mo(d//a) for a in ds(gcd(d,n)))

pp=(29,31,37,41)
m=prod(pp)
counts=[0]*8
for t in (1,2,3):
    for missing in combinations(pp,t):
        Q=prod(missing)
        P=m//Q
        for d,u,l,k,nu,A in product((8,9,12,17,19), (1,2,3,5),(-7,-1,0,3,8),
                                     (-3,0,1,2),(-5,-1,2,7),(-3,0,4)):
            if gcd(u,d)>1: continue
            T0=nu*pow(u,-1,d)%d
            assert T0
            acc=F(0)
            for a in ds(d):
                assert sorted(m*t0%a for t0 in range(a))==list(range(a))
                zcnt=0
                for j in range(a):
                    tau=d//a*j
                    T=T0+tau
                    n=l*(T+d*A)-P*k
                    assert all((n-l*(T+d*A))%p==0 for p in pp if p not in missing)
                    assert (n*u*pow(m,-1,d)-l*nu*pow(m,-1,d)
                             + (k*pow(Q,-1,d)-l*tau*pow(m,-1,d))*u)%d==0
                    counts[t-1]+=1
                    if T%d==0:
                        assert T==d
                        zcnt+=1
                assert zcnt==int(nu%(d//a)==0)
                acc+=F(mo(a)*zcnt,a)
            assert acc==F(ram(d,nu),d)

for d,Q,M,x in product((8,9,12,17,19),(29,31,37),(F(1,5),F(1),F(7,2),F(11),F(23)),(-5,0,1,3)):
    pairs=range(-int(M),int(M)+1)
    assert sum(abs(ram(d,k)) for k in pairs if k)<=2*M*len(ds(d))
    assert sum(abs(ram(d,k*pow(Q,-1,d)-x)) for k in pairs)<=(d+2*M)*len(ds(d))
    counts[3]+=1
    if M<1: counts[4]+=1

for z,s,q,B,b,g,j in product(*[(F(a),F(b)) for a,b in (
        ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),('.2899','.2903'),
        ('0','.0054'),('0','.00275'),('0','.0006'))]):
    k=z+q+s-1
    J0=z-q+s
    J1=s-k-j
    W=z-g
    base1=s/2+k-z/2-B+j
    base2=(q-s-z)/2+k-B/2+j
    assert base1-s/4<F('-.05')
    max_mass=b+W-B+j+s/2
    assert max_mass-W<=F('-.1336')
    assert J0-J1+max(0,max_mass-W,max_mass-W/2)<F('-.1063')
    assert base2<=F('-.0054825')
    counts[5]+=1
    assert (2*s-B-F('.0230')-J1)>J0  # ell_1 aperture is larger than J0.
    counts[6]+=1
    assert s-k-j>J0
    counts[7]+=1

assert all(counts)
print("active products, restored zero angles, signed k endpoints and budgets",counts)
