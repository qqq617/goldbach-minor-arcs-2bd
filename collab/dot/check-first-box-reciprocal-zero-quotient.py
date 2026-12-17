#!/usr/bin/env python3
"""Common-level reciprocal peak congruences and exact first-box margins."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def fit(lo,hi,r,q):
    start=lo+(r-lo)%q
    return list(range(start,hi+1,q))


zero=reduced=bad=0
# Force compatible examples of both signs; allow a or b to divide D1.
for ab,S,T,D1,c0,z,R in product([(3,5),(3,7),(5,7)],
                                   [17],[19],[1,3,5,7,15,21,35],
                                   range(1,15),range(-3,4),range(-2,3)):
    a,b=ab
    p0=11*D1
    D2=23
    c=D2*c0
    if gcd(c,p0*S*T)>1:
        continue
    zs,zt=z,z-p0*R
    ys,yt=a*zs,b*zt
    A=(-c*zs+p0*S*((c*R)*pow(S,-1,T)%T))%(p0*S*T)
    # CRT: A+c zs is 0 mod p0*S, and A+c zt is 0 mod p0*T.
    while A==0 or A%D2==0:
        A += p0*S*T
    assert (c*ys+A*a)%(p0*S)==0 and (c*yt+A*b)%(p0*T)==0
    m=(b*ys-a*yt)//p0
    assert (b*ys-a*yt)==m*p0 and m==a*b*R
    assert (c*zs+A)%p0==0 and (c*zt+A)%p0==0
    assert (c*zs+A)%S==0 and (c*zt+A)%T==0
    assert c*zs+A!=0 and c*zt+A!=0
    if m==0:
        assert zs==zt and (c*zs+A)%(p0*S*T)==0
        zero+=1
    else:
        reduced+=1
    bad+=bool(gcd(a*b,D1)>1)
print(zero,"zero quotient,",reduced,"reduced signed quotient,",bad,"shared-amplifier D1 tests")


crt=valid=0
for a,b,D1,c0,U,A,m in product([3,5],[7],range(1,12),range(1,9),[19],
                               [2,4,11,13,27],range(-7,8)):
    p0=13*D1
    # c0 here is the actual c label in the congruence after multiplying U.
    c=U*c0
    if gcd(c,p0)>1:
        continue
    Y=160
    r=(-A*a*pow(c,-1,p0))%p0
    ys=[y for y in fit(-Y,Y,r,p0) if (b*y-m*p0)%a==0]
    step=p0*a//gcd(p0,a)
    assert len(ys)<=1+2*Y//step
    if len(ys)>1:
        assert all(y2-y1==step for y1,y2 in zip(ys,ys[1:]))
    for y in ys:
        t=(b*y-m*p0)//a
        assert b*y-a*t==m*p0
        if (c*t+A*b)%p0==0:
            valid+=1
    crt+=1
print(crt,"simultaneous CRT boxes;",valid,"compatible second-coordinate records")
for a,DD,V in product([3,5,7,11],range(25,66,5),range(23,45,5)):
    total=sum((1+F(V*gcd(a,d1),a) for d1 in range(DD,2*DD)),F(0))
    # The a|D1 rows are counted in the original D1 interval.
    assert sum(d1%a==0 for d1 in range(DD,2*DD)) <= F(DD,a)+1
    assert total<=F(4*DD*V,a)


rows=[]
for x,y,d,q in product(*(list(map(F,z.split())) for z in [
    '.14995 .15005','.25995 .26005','.199815 .20006','.5624 .5625'])):
    f=x+y+d-q
    h=2*q+f-1
    alpha=F('.018')
    assert y-h-alpha>F('.069')
    rows.append([2*f-y,2*f-y-alpha,2*f+h-y-3*alpha])
e,e1,z=map(max,zip(*rows))
assert [e,e1,z]==list(map(F,['-.164530','-.182530','-.045970']))
assert (F('.011125')+e)/2==F('-.0767025')
assert z+F('.036')+F('.003')==F('-.006970')
assert z+F('.04')==F('-.005970')
print(len(rows),"exact correlated corners",e,e1,z)
