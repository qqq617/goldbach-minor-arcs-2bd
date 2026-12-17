#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as F
from math import gcd,ceil


def prime(p):
    return p>1 and all(p%d for d in range(2,int(p**.5)+1))

rows=0
for P in [7,11,17,23,31,43,59]:
    amps=[a for a in range(P+1,2*P+1) if prime(a)]
    for a,s,u,c,m in product(amps,[71,83],[1,3,7,11,101],[2,5,13],
                                 range(-13,14)):
        if m%a==0 or gcd(c*s,a)!=1:
            continue
        Bs=[b for b in amps if (b*s*u-c*m)%a==0]
        if u%a==0:
            assert not Bs
        else:
            res=c*m*pow(s*u,-1,a)%a
            assert len(Bs)<=1
            assert all(b%a==res for b in Bs)
        rows+=1
print(rows,"signed modulo-a amplifier recoveries")

for L,d in product(range(1,71),range(1,71)):
    n=sum(1 for m in range(-L,L+1) if m and m%d==0)
    assert n==2*(L//d) and n<=F(2*L,d)

e=[]
for x,y,d,q in product(*(list(map(F,z.split())) for z in [
     '.14995 .15005','.25995 .26005','.199815 .20006','.5624 .5625'])):
    f=x+y+d-q
    h=2*q+f-1
    a=F('.018')
    geo=2*q+f+y+a
    for beta,k in [(1,F('.056')),(0,F('.074'))]:
        exponent=1+beta*a+(f-a)+2*h+k-geo
        assert exponent==h+f-y+(beta-2)*a+k
    e.append([h+f-y-a,h+f-y-2*a])
mx=list(map(max,zip(*e)))
assert mx==list(map(F,['-.057730','-.075730']))
assert [mx[0]+F('.056'),mx[1]+F('.074')]==[F('-.001730')]*2
print(len(e),"correlated aperture corners",mx)
