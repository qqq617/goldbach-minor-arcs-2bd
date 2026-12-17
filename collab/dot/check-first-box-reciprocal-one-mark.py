#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

pos=neg=0
for a,b,D1,c0,z,r in product([3,5],[7],[1,3,5,7,21,35],range(1,8),
                             range(-3,4),range(-11,12)):
    if not r or r%b==0:
        continue
    p0=11*D1
    s,t,D2=17,19,23
    c=D2*c0
    if gcd(c,p0*s*t)>1:
        continue
    W=s*(c*r*pow(b*s,-1,t)%t)
    A=(p0*W-c*z)%(p0*s*t)
    while A==0 or A%D2==0:
        A+=p0*s*t
    ys,yt=a*z,b*z-p0*r
    m=(b*ys-a*yt)//p0
    assert m==a*r and m%b
    assert (c*ys+A*a)%(p0*s)==0 and (c*yt+A*b)%(p0*t)==0
    J=c*z+A
    assert J and J%p0==0 and J%s==0
    assert b*J-c*p0*r and (b*J-c*p0*r)%t==0
    if r>0:
        pos+=1
    else:
        neg+=1
    assert (-m)%b and (-m)%a==0
print(pos,neg,"one-mark cases, both signs")
rows=[]
for x,y,d,q in product(*(list(map(F,z.split())) for z in [
    '.14995 .15005','.25995 .26005','.199815 .20006','.5624 .5625'])):
    f=x+y+d-q
    h=2*q+f-1
    a=F('.018')
    rows.append(2*f+h-y-3*a+a+F('.027'))
assert max(rows)==F('-.000970')
print(len(rows),"exact corners",max(rows))
