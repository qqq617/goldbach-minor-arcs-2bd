#!/usr/bin/env python3
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd

def divisors(n):
    return [a for a in range(1,n+1) if n%a==0]

def units(n):
    return [v for v in range(n) if gcd(v,n)==1]

c0=c1=c2=c3=0
for d,b,A,q in product(range(2,24),(1,2,3),range(1,22),(5,8,11)):
    if gcd(d,b*A)==0 or gcd(d,b)>1 or A%d==0: continue
    a=gcd(d,A); d1=d//a
    hist=Counter()
    for h in units(d):
        y0=(-A*pow(b*h,-1,d))%d
        for t in range(q):
            Y=y0+d*t
            assert Y and Y%a==0
            hist[Y//a]+=1
            c0+=1
    assert hist==Counter({Y:len(units(d))//len(units(d1))
                         for Y in range(d1*q) if gcd(Y,d1)==1})

for d,A,b,a0 in product(range(2,23),range(1,26),(1,2,3),range(1,8)):
    if gcd(d,b)!=1: continue
    m=23*29*31*37
    h=units(d)[-1]
    x=(A*pow(b*m*h,-1,d))%d
    for g in (1,23,29,23*31):
        assert (a0*g*x%d==0)==(A*a0%d==0)
        c1+=1
    if A*a0%d==0:
        for rho in range(a0):
            assert len({x*(rho+a0*j)%d for j in range(-6,7)})==1
            c2+=1

M=23*29*31*37
for sign,a0 in product((-1,1),range(1,16)):
    for rho in range(a0):
        support=[k for k in range(-400,401) if 220<=sign*k<=400 and
                 (k-rho)%a0==0 and gcd(k,M)==1]
        assert support
        normal=sum(1+(abs(k)%5) for k in support)
        tau={k:Q(1+(abs(k)%5),normal) for k in support}
        B=sum((Q(k%7-3) for k in support if k%4),Q(0))
        centered={k:Q(k%7-3)*(k%4!=0)-B*tau[k] for k in support}
        assert sum(tau.values())==1 and sum(centered.values())==0
        assert all((k-rho)%a0==0 and gcd(k,M)==1 for k in centered)
        c3+=1

mnlong=mnshort=Q(100)
e0=err=-1
for z,s,q,b in product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),
                       map(Q,(".5624",".5625")),map(Q,("0",".0054"))):
    F=z+s-q
    mnlong=min(mnlong,b+s/2+s-Q(".145")-z)
    mnshort=min(mnshort,b+s/2-Q(".145"))
    e0=max(e0,-F,-F+b+s-z)
    h=z+s+q-1
    err=max(err,q+2*h-z-2*s-b)
    assert s-b>Q(".2944") and (b+s)/2<s
assert mnlong==Q(".014785") and mnshort==Q(".004945")
assert e0==Q("-.012") and err==Q("-.02245")
print(c0,c1,c2,c3,mnlong,mnshort,e0,err)
