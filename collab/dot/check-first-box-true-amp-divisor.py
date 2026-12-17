#!/usr/bin/env python3
"""Finite positive-class, CRT, and rational-frame checks only."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def norm2(z):
    return int(z.real*z.real+z.imag*z.imag)


rows=0
for c0,d0,g,a in product(range(1,23),range(1,21),range(1,12),[3,5,7,11]):
    if gcd(d0,a*g)>1:
        continue
    w=lambda s: complex((s*a)%11-5,(s*d0)%13-6)
    S=range(1,85)
    res=(c0*pow(d0,-1,a*g))%(a*g)
    real=sum(norm2(sum((w(s) for s in S if s%g==i and
                       (c0-d0*s)%(a*g)==0),0j)) for i in range(g))
    sub=[s for s in S if s%(a*g)==res]
    assert real==norm2(sum((w(s) for s in sub),0j))
    assert all((s-t)%(a*g)==0 for s,t in zip(sub,sub[1:]))
    major=sum(norm2(sum((w(s) for s in S if s%(a*g)==i),0j))
              for i in range(a*g))
    assert real<=major
    rows+=1
print(rows,"exact positive equal-amplifier class tests")


locks=crt=0
for a,b,g,u,v,c0,d0,s,t in product([3,5],[7],range(1,4),range(1,7),
                                   range(1,5),range(1,9),range(1,7),
                                   range(1,7),range(1,7)):
    L=a*b
    if gcd(u*v*c0*d0*s*t,L)!=1:
        continue
    th=u*pow(v,-1,L)%L
    ka=th*pow(s,-1,a)%a
    kb=th*pow(t,-1,b)%b
    kap=(ka+a*((kb-ka)*pow(a,-1,b)%b))%L
    assert (d0*u-c0*v*kap)%L==0 if ((c0-d0*s)%a==0 and (c0-d0*t)%b==0) else (d0*u-c0*v*kap)%L!=0
    locks+=1
for c,L,kap,j,B,Q in product([5,7,11,13,19,23],[6,10,15,21],
                            range(0,11),range(-5,7),range(-4,5),[2,5,11]):
    if gcd(c,L*Q)>1:
        continue
    for d in range(c*kap%(L),c*L,L):
        if gcd(c,d)>1:
            continue
        x=d*pow(L,-1,c)%c
        left=j*d+L*B*pow(d*Q,-1,c)
        right=c*j*kap+L*(j*x+B*pow(L*Q,-1,c)*pow(x,-1,c))
        assert (left-right)%(c*L)==0
        crt+=1
print(locks,"factor-dependent residue gates and",crt,"termwise CRT phases")


records=[]
a=F('.018')
for x,y,d,q in product(*(list(map(F,z.split())) for z in [
    '.14995 .15005','.25995 .26005','.199815 .20006','.5624 .5625'])):
    f=x+y+d-q
    h=2*q+f-1
    assert 2*a<f<F('.1336') and 3*a<F('.1336')
    assert q+f+a<F(2,3) and 0<h<y and h>y/4 and 10*y<27*h
    records.append((2*f+h-y-a,2*h-q,
        5*f/4+2*h-q+F(1,4)-y/2-a,
        q+f+3*y/2-1-a/2+max(0,F(1,4)+f/4-y)))
mx=list(map(max,zip(*records)))
assert mx==list(map(F,['-.009970','-.217180','-.055605','-.006875']))
print(len(records),"correlated corners",mx)
