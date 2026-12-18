#!/usr/bin/env python3
"""Ramanujan normalization, exact signed support, nonprimitive angular rows."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

count=[0]*7

def ds(n):
    n=abs(n)
    return [d for d in range(1,n+1) if n%d==0]

def mob(n):
    p=2
    out=1
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            out=-out
        p+=1
    if n>1: out=-out
    return out

def phi(n):
    return sum(gcd(k,n)==1 for k in range(n))

for c,N,U,D in product((-72,-45,-12,-1,1,12,45,72),range(-35,36), (2,7,11),(31*37,37*41)):
    q=abs(c)
    g=gcd(q,N)
    ram=F(mob(q//g)*phi(q),phi(q//g))
    literal=sum(F(U*mob(h),h)*int(N%(c//h)==0) for h in ds(c))
    assert literal==F(U,q)*ram
    count[0]+=1
    for h in ds(c):
        c1=c//h
        if N%c1==0:
            eta=N//c1
            assert F(-eta*U,h*D)==F(-N*U,c*D)
            count[1]+=1
        assert F(U,h)/abs(c1)==F(U,abs(c))
        if F(abs(c),U)>3:
            # Signed compact normalized test (either sign) vanishes at 0
            # and outside [1,3] in absolute value; the translation contributes
            # only a complex phase and cannot create any retained host n.
            for n in range(-12,13):
                assert not(1<=abs(F(n*c,U))<=3)
                count[2]+=1

for c1,a1,r,p,j in product((-91,-72,-45,-12,12,45,72,91),range(-30,31),
                            (17,19,23),(29,31,37),range(-6,7)):
    if not 0<2*abs(a1)<abs(c1) or gcd(c1,r*p)>1: continue
    x1=r*a1
    x0=x1%abs(c1)
    assert x0!=0 and x1!=j*c1 and x0!=j*c1
    assert F(x1-x0,c1).denominator==1
    n=(x0*pow(c1,-1,p))%p
    assert (x0-n*c1)%p==0 and x0-n*c1!=0
    count[3]+=1
    if gcd(x0,abs(c1))>1: count[4]+=1

def aoff(u,c): return u*u*c*(c+u)
def adiag(u,c,K): return u*c*(c+u)*(c+u/K)
for u,c,K,h in product((F(1,17),F(1,3),F(1)),(F(1,23),F(4,7),F(1)),(F(5),F(11)),(2,7,23)):
    assert aoff(u/h,c/h)==aoff(u,c)/h**4
    assert adiag(u/h,c/h,K)==adiag(u,c,K)/h**4
    count[5]+=1
for n,s,q in product(*[(F(a),F(b)) for a,b in (
        ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'))]):
    B=F('.2899')
    base=max(q/4+s-3*n/4-3*B/4,3*q/4+s-F(1,2)-3*B/4)
    assert base-F('.0230')/2<=F('-.0055775')
    count[6]+=1
assert all(count)
print("all-divisor and pre-lift large-h checks",count)
print("conservative relative linear corner",-0.0055775)
