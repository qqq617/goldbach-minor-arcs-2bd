#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter


num=Counter()
rec=0
for a,b,pX,D1,D2,c0,g,s,t,A in product([3],[5],[11,13],
    [1,3,5,7,15,21],[23],range(211,259),[1,2,3],[17,19],[17,19],[2,29,31]):
    if s==t or gcd(c0,A)>1 or gcd(c0*D2,pX*D1*s*t)>1:
        continue
    if gcd(A*D2,pX*s*t)>1 or (c0-pX*s)%g or (c0-pX*t)%g or c0<=pX*max(s,t):
        continue
    ks=(c0-pX*s)//g
    kt=(c0-pX*t)//g
    c=c0*D2
    p0=pX*D1
    for js,jt in product(range(-2,3),repeat=2):
        ys=(-A*g*a*pow(c,-1,p0*s))%(p0*s)+js*p0*s
        yt=(-A*g*b*pow(c,-1,p0*t))%(p0*t)+jt*p0*t
        ns=a*A+ks*D2*ys
        nt=b*A+kt*D2*yt
        assert ns%(pX*s)==0 and nt%(pX*t)==0
        ms,mt=ns//(pX*s),nt//(pX*t)
        W,wr=divmod(b*ms-a*mt,D1)
        assert wr==0
        assert (b*ms-D1*W)%a==0 and (b*ms-D1*W)//a==mt
        assert c0*ms!=a*A and c0*mt!=b*A
        assert (c0*ms-a*A)%(D1*ks)==0 and (c0*mt-b*A)%(D1*kt)==0
        assert ks!=kt and (ks-kt)%pX==0 and (c0*pow(ks,-1,pX))%pX==g
        assert (c0-g*ks)//pX==s and (c0-g*kt)//pX==t
        assert pX*s*ms!=a*A and pX*t*mt!=b*A
        assert (pX*s*ms-a*A)%(D2*ks)==0 and (pX*t*mt-b*A)%(D2*kt)==0
        act_s,act_t=ks%a==0,kt%b==0
        if act_s:
            assert ms%a==0
        if act_t:
            assert mt%b==0
        if W:
            num[act_s,act_t,W>0]+=1
        if act_s and act_t:
            e=gcd(D1,a*b)
            diff=ms//a-mt//b
            r,rr=divmod(diff,D1//e)
            assert rr==0 and W==(a*b//e)*r
            rec+=1
print("signed nonzero examples by gate profile",sorted(num.items()))
assert all(num[p,q,z] for p,q,z in product([False,True],repeat=3))
print(rec,"exact both-active typed reconstructions")


rows=[]
for x,y,d,q in product(*(list(map(F,z.split())) for z in [
    '.14995 .15005','.25995 .26005','.199815 .20006','.5624 .5625'])):
    f=x+y+d-q
    h=2*q+f-1
    a=F('.018')
    geo=2*q+f+y+a
    assert 1+2*a+2*h-geo==h+a-y
    assert 1+a+2*h-geo==h-y
    rows.append([h+a-y+F('.060'),h-y+F('.080')])
mx=list(map(max,zip(*rows)))
assert mx==list(map(F,['-.009390','-.007390']))
print(len(rows),"exact frame corners",mx)
