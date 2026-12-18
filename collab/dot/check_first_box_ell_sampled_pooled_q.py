"""Exact finite signed-collision and lattice-endpoint checks; not an analytic estimate."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

rs=(11,13,17,19)
m=prod(rs)
K=4
digits=[j for j in range(-K,K+1) if j]
local=rank2=common=ap=collisions=wide=0
for a,a1 in product(range(1,37),repeat=2):
    if gcd(a,a1)!=1 or any(gcd(a*a1,r)!=1 for r in rs):
        continue
    slots=[]
    for r in rs:
        vv=[(u,v,(a1*u-a*v)//r) for u,v in product(digits,repeat=2)
            if (a1*u-a*v)%r==0]
        slots.append(vv)
        rr=any(u*y!=v*x for (u,v,_),(x,y,_) in product(vv,repeat=2))
        if rr:
            assert len(vv)<=64*(1+F(K*K,r))
            rank2+=1
        else:
            for u,v,j in vv:
                l=gcd(u,v);x,y=u//l,v//l
                assert gcd(x,y)==1 and (a1*x-a*y)%r==0
                if a1*x-a*y==0:
                    assert (x,y) in ((a,a1),(-a,-a1))
                    common+=1
        for u,v,j in vv:
            if j:
                w=gcd(a,j)
                assert u%w==0
                assert (r-(a1*u//w)*pow(j//w,-1,a//w))%(a//w)==0
                assert v==(a1*u-r*j)//a
                ap+=1
            elif a>K and a1>K:
                raise AssertionError("zero j4 with both caps strictly below a,a'")
            local+=1
    lookup=defaultdict(list)
    for t in slots[3]:lookup[t[2]].append(t)
    for x,y,z in product(*slots[:3]):
        for t in lookup[-(x[2]+y[2]+z[2])]:
            tup=[x,y,z,t]
            B=sum(u*m//r for r,(u,_,_) in zip(rs,tup))
            B1=sum(v*m//r for r,(_,v,_) in zip(rs,tup))
            assert B and B1
            assert a1*B==a*B1 and B%a==0 and B1%a1==0
            k=B//a
            for gg in (1,2,3,5,7,11):
                if k%gg or gcd(gg,m)!=1:continue
                q,q1=a*gg,a1*gg
                assert q*(k//gg)==B and q1*(k//gg)==B1
                assert gcd(q*q1,m)==1 and B%gg==0
            if a>K and a1>K and max(a,a1)>2*K:
                assert all(t0[2] for t0 in tup)
                wide+=1
            collisions+=1

tab={}
for tup in product(digits,repeat=4):
    B=sum(u*m//r for u,r in zip(tup,rs))
    assert B not in tab
    tab[B]=tup
    assert all(B%r for r in rs)

assert local>0 and collisions>0 and wide>0 and rank2>0 and common>0
print(local,rank2,common,ap,collisions,wide,len(tab))
