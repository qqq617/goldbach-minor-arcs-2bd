#!/usr/bin/env python3
"""Exact common translated IE/fiber, lattice counts, and adaptive powers."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd

counts=[0]*7

def divisors(d): return [a for a in range(1,d+1) if d%a==0]

def mob(a):
    s=1
    p=2
    while p*p<=a:
        if a%p==0:
            a//=p
            if a%p==0: return 0
            s=-s
        p+=1
    return -s if a>1 else s

for d,p,p1,h,nu,ks in product((9,12,17,25,45), (47,53), (59,61), (1,2),
                              (-5,1,3,5), ((-3,2),(0,1),(1,0),(0,0))):
    m=23*31*p*p1
    if gcd(m*h,d)>1: continue
    f=gcd(nu,d)
    us=[u for u in range(1,d) if gcd(u,d)==1]
    B=(m//p)*ks[0]+(m//p1)*ks[1]+(m//31)*2+(m//23)*3
    assert sum(mob(a) for a in divisors(gcd(B,d)))==int(gcd(B,d)==1)
    for a in divisors(d):
        for t in range(a):
            Ts=Counter()
            for u in us:
                T=(nu*h*pow(u,-1,d)+t*(d//a)*m)%d
                Ts[T]+=1
                lhs=F(nu*h*B*pow(m*u,-1,d),d)+F(t*B,a)
                rhs=F(T*B*pow(m,-1,d),d)
                assert (lhs-rhs).denominator==1
                y1=(T*pow(p,-1,d))%d
                y2=(T*pow(p1,-1,d))%d
                assert (p*y1-p1*y2)%d==0
                counts[0]+=1
                if 0 in ks: counts[1]+=1
            assert max(Ts.values())<=f
            if f>1: counts[2]+=1

for d,p,p1,x,y,M in product((91,97,121,143,169),(173,179),(181,191),
                            (-23,-3,0,15,43),(-17,0,7,37),(1,2,3,4)):
    assert gcd(d,p*p1)==1 and 2*M*M<d
    xy=[(a,b) for a in range(x,x+M+1) for b in range(y,y+M+1) if (p*a-p1*b)%d==0]
    if len(xy)>1:
        diffs=[(a-xy[0][0],b-xy[0][1]) for a,b in xy[1:]]
        for a,b in diffs:
            assert a!=0 and b!=0
            f=gcd(a,d)
            assert f==gcd(b,d)
            assert (p1-p*(a//f)*pow(b//f,-1,d//f))%(d//f)==0
            counts[3]+=1
        for (a,b),(c,e) in product(diffs,repeat=2):
            assert (a*e-b*c)%d==0 and a*e-b*c==0
            counts[4]+=1
    if any(a==0 or b==0 for a,b in xy): counts[5]+=1

ref=[]
for z,s,q,b in product(*[(F(a),F(b)) for a,b in (
        ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
        ('.2899','.2903'))]):
    ref.append(3*(z+q+s-1)/2-z/2-b/2)
    for j,N0 in ((F('.0410'),F('.0280')),(F(0),F('.1100')),
                  (F('.0550'),F(0)),(F('.02'),F('.04'))):
        assert N0+2*j<=F('.1100')
        assert ref[-1]+j+N0/2<=F('-.0058725')
        counts[6]+=1
assert max(ref)==F('-.0608725')
assert all(counts)
print("common shifted IE, translated lattice and corner checks",counts)
print("small nonzero relative bound",-0.0058725)
