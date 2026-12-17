#!/usr/bin/env python3
"""Arithmetic and closed six-corner audit for #478 full-m k>=4 AP slice."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm

def factor(n):
    L=[];p=2
    while p*p<=n:
        e=0
        while n%p==0:n//=p;e+=1
        if e:L.append((p,e))
        p+=1
    if n>1:L.append((n,1))
    return L

def mob(n):
    L=factor(n)
    return 0 if any(e>1 for _,e in L) else (-1)**len(L)

def phi(n):
    r=n
    for p,_ in factor(n):r=r//p*(p-1)
    return r

def divs(n):
    V=[1]
    for p,e in factor(n):V=[v*p**j for v in V for j in range(e+1)]
    return V

eulers=0
for d,b,e in product(range(1,23),range(1,23),range(1,31)):
    left=Q(b*d*e,phi(b*d*e))
    right=Q(b*d,phi(b*d))*sum((Q(mob(v)**2,phi(v)) for v in divs(e) if gcd(v,b*d)==1),Q(0))
    assert left==right
    eulers+=1

no_wrap=0
for p,d,w in product((21,33,35,55,77,143,221),range(2,18),range(1,11)):
    if gcd(p,d*w)!=1:continue
    # Finite version of requiring both sides smaller than p/2.
    A=max(0,p//2-1)
    J=max(0,(p//2-1)//(w*d*d))
    for j in range(-J,J+1):
        rhs=w*d*d*j
        for n in range(-A,A+1):
            if (n-rhs)%p!=0:continue
            assert n==rhs and n%d==0
            no_wrap+=1

den=10**6
B=(146161,147033,147325,499179,60769,147650)
theta=Q(7,64); cap=Q(2200,den); Z=Q(49000,den)
M={}
def chk(k,v):M[k]=max(M.get(k,Q(-100)),v)
for eps in product((-5,5),repeat=6):
    a,b,c,pi,e,s=[Q(x+z,den) for x,z in zip(B,eps)]
    n=a+b+c;q=pi+e;f=n-q+s;h=n+q+s-1;r=2*s-h
    assert 1+f+h-2*n-2*s==0
    for G in (Q(0),f):
        for d in (Q(0),cap):
            E=h+2*s-n-G/2+Q(3,2)*(G-f)+Q(3,2)*d
            chk('Pole',E)
            chk('Regular',E+max(0,(d+r-(3-2*theta)*Z)/2,d+r-s+theta*Z))
            chk('Moving gates',E-s/2+G/2)
            chk('Switched L0/U',G+r-2*s+2*theta*Z)
assert M['Regular']*64*den==-49928
assert M['Pole']*64*den==-504160
assert M['Moving gates']*64*den==-4326688
assert M['Switched L0/U']*64*den==-6986064
print("exact:",eulers,"Euler expansions;",no_wrap,"no-wrap integer cases; 64 corners")
for k,x in M.items():print(k,x,float(x))
