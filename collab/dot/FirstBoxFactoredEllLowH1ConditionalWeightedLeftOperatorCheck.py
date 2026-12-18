#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

cnt=[0]*9
# Compare complete pair periods including genuine w-unit exclusions,
# independent choices of primitive divisors, and varying two-prime rows.
for w,w1,A,A1,z,z1 in product((4,6,9,10,15),(4,6,9,10,15),
                               (19*23,19*29),(19*23,23*31),(-3,1,5),(-2,1,7)):
    L=lcm(w,w1)
    if gcd(A*A1,L)>1: continue
    for d,d1 in product((x for x in range(1,w+1) if w%x==0),
                        (x for x in range(1,w1+1) if w1%x==0)):
        if gcd(z,d)>1 or gcd(z1,d1)>1: continue
        u=pow(A*z,-1,d) if d>1 else 0
        v=pow(A1*z1,-1,d1) if d1>1 else 0
        t=F(7*u,d)-F(3*v,d1)
        lin={}
        rec={}
        for M in range(L):
            if gcd(M,w)>1 or gcd(M,w1)>1: continue
            M1=pow(M,-1,L)
            for box,y in ((lin,M),(rec,M1)):
                key=(t*y)%1
                box[key]=box.get(key,0)+1
            cnt[0]+=1
        assert lin==rec
        cnt[1]+=1

for T,d,h in product(range(1,22),range(1,15),range(1,26)):
    if T*d%h: continue
    b=gcd(h,d)
    assert T%(h//b)==0 and gcd(h//b,d//b)==1
    assert F(T*T*b*b,h)>=T*b
    cnt[2]+=1

AV=(19*29,19*31,23*29,23*31)
for R in (6,11,20):
    bags={}
    for d,n,u,A in product(range(R,2*R+1),(-5,-3,-1,1,2,4),
                            (-4,-2,1,3,5),AV):
        if gcd(A*u,d)>1: continue
        theta=F(n*pow(A*u,-1,d),d)%1
        bags.setdefault(theta,[]).append((d,n,u,A))
    divisions={}
    for pool in bags.values():
        for (d,n,u,A),(d1,n1,u1,A1) in product(pool,repeat=2):
            h=gcd(d,d1)
            D,D1=d//h,d1//h
            assert n%D==0 and n1%D1==0
            nn,nn1=n//D,n1//D1
            carrier=nn*A1*u1-nn1*A*u
            assert carrier%h==0
            if carrier:
                key=(D,D1,nn,nn1,u,u1,A,A1)
                divisions.setdefault(key,set()).add(h)
                cnt[3]+=1
            else:
                assert A==A1 and nn*u1==nn1*u
                cnt[4]+=1
            if A!=A1 and gcd(A,A1)>1: cnt[5]+=1
    for (D,D1,nn,nn1,u,u1,A,A1),hh in divisions.items():
        carrier=abs(nn*A1*u1-nn1*A*u)
        assert carrier>0 and all(carrier%h==0 for h in hh)
        cnt[6]+=1

sep=min(2*(F(s)-F(z)) for s,z in product(('.29989','.300185'),('.28995','.29005')))
assert sep==F('.01968')
assert all(cnt[:7])
cnt[7]=1
cnt[8]=len(AV)
print("finite checks",cnt)
print("complete M period separation",float(sep))
