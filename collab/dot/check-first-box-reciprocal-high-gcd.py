#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as F
from math import gcd

rec=unit=one=0
for a,b,px,D1,D2,c0,s,t,A in product([3],[5],[11,13],[1,3,5,7,15],[23],
  [211,223,229,233,239,241,251],[17,19],[17,19],[2,29,31]):
    if s==t or gcd(c0,A)!=1 or gcd(c0*D2,px*D1*s*t)>1:
        continue
    if gcd(A*D2,px*s*t)>1 or c0<=px*max(s,t) or gcd(c0,a*b)>1:
        continue
    p0=px*D1
    c=c0*D2
    ks,kt=c0-px*s,c0-px*t  # g=1 finite model
    for j,k in product(range(-2,3),repeat=2):
        ys=(-A*a*pow(c,-1,p0*s))%(p0*s)+j*p0*s
        yt=(-A*b*pow(c,-1,p0*t))%(p0*t)+k*p0*t
        m,mr=divmod(b*ys-a*yt,p0)
        assert mr==0
        us,r1=divmod(c*ys+A*a,p0*s)
        ut,r2=divmod(c*yt+A*b,p0*t)
        assert r1==r2==0
        assert us and ut
        assert b*s*us-c*m==a*t*ut and b*s*us-c*m
        rec+=1
        if m%a:
            assert us%a and (c*m*pow(s*us,-1,a))%a==b%a
            unit+=1
        if m%a==0 and m%b:
            r=m//a
            assert (c*r+t*ut)%b==0
            assert us%a==0 and t*ut+c*r==b*s*(us//a)
            assert t*ut+c*r
            one+=1
print(rec,unit,one,"actual recovery / unit b / one-divider congruences")


from itertools import product
mx=[]
for x,y,d,q in product(*(list(map(F,z.split())) for z in [
    '.14995 .15005','.25995 .26005','.199815 .20006','.5624 .5625'])):
    f=x+y+d-q
    h=2*q+f-1
    a=F('.018')
    G=f-a
    R0=a+y-h
    den=2*q+f+y+a
    for be in [0,1,2]:
        assert 1+be*a+G+R0+2*h-den==f+(be-1)*a
    assert y-h-a-F('.013')>0
    assert 1+G+y-h+2*h-den==f-2*a
    mx.append([f+a-F('.067'),f-F('.049'),f-a-F('.031'),f-2*a-F('.013')])
assert list(map(max,zip(*mx)))==[F('-.001240')]*4
print(len(mx),"exact common-margin corners",F('-.001240'))
