#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd


def allprime(n):
    return n>1 and all(n%k for k in range(2,int(n**.5)+1))


count=fall=0
for a,b,pX,D1,D2,c0,g,s,t,A in product([3],[5],[11,13],[1,3,5,7],[23],
     [107,109,137,187,229,251,283,307],[1,2,3],[17,19],[17,19],[2,4,29,31]):
    if gcd(c0,A)!=1 or gcd(c0*D2,pX*D1*s*t)!=1:
        continue
    if not all(allprime(p) for p in [pX,s,t,D2]) or gcd(A*D2,pX*s*t)!=1:
        continue
    if (c0-pX*s)%g or (c0-pX*t)%g or c0<=pX*max(s,t):
        continue
    ks=(c0-pX*s)//g
    kt=(c0-pX*t)//g
    c=c0*D2
    p0=pX*D1
    for js,jt in product(range(-2,3),repeat=2):
        ys=(-A*g*a*pow(c,-1,p0*s))%(p0*s)+js*p0*s
        yt=(-A*g*b*pow(c,-1,p0*t))%(p0*t)+jt*p0*t
        Ns=a*A+ks*D2*ys
        Nt=b*A+kt*D2*yt
        assert Ns%(pX*s)==0 and Nt%(pX*t)==0
        ms,mt=Ns//(pX*s),Nt//(pX*t)
        Ls,Lt=ks*D1*D2,kt*D1*D2
        assert Ls*(F(a*A,c0*Ls)+F(A*g*a,c*p0*s)+F(ys,p0*s))==ms
        assert Lt*(F(b*A,c0*Lt)+F(A*g*b,c*p0*t)+F(yt,p0*t))==mt
        w=b*ms-a*mt
        assert (b*ms-w)%a==0 and w%D1==0
        if abs(w)<D1:
            assert w==0
        assert (c0*ms-a*A)%(D1*ks)==0
        assert (c0*mt-b*A)%(D1*kt)==0
        assert c0*ms!=a*A and c0*mt!=b*A
        assert pX*s*ms!=a*A and pX*t*mt!=b*A
        assert (pX*s*ms-a*A)%(D2*ks)==0
        assert (pX*t*mt-b*A)%(D2*kt)==0
        m=(b*ys-a*yt)//p0
        assert b*ys-a*yt==p0*m
        if s!=t:
            assert ks!=kt and (ks-kt)%pX==0
            assert (c0*pow(ks,-1,pX))%pX==g
            assert (c0-g*ks)//pX==s and (c0-g*kt)//pX==t
            count+=1
        else:
            assert m%s==0
            fall+=1
print(count,"distinct divisor reconstruction tests;",fall,"same-mark congruences")


pts=[]
for x,y,d,q in product(*(list(map(F,z.split())) for z in [
    '.14995 .15005','.25995 .26005','.199815 .20006','.5624 .5625'])):
    f=x+y+d-q
    h=2*q+f-1
    a=F('.018')
    geo=2*q+f+y+a
    assert 1+2*a+2*h-geo==h+a-y
    pts.append(h+a-y)
assert max(pts)==F('-.069390')
assert F('.060')<F('.199815')
print(len(pts),"correlated equality-sector corners",max(pts))
