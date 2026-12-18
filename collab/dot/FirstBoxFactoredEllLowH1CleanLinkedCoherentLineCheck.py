#!/usr/bin/env python3
"""Exact coherent equality, normalized IE and all full-line cost corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd

counts=[0]*8

def ds(n): return [i for i in range(1,n+1) if n%i==0]

def phi(n): return sum(gcd(i,n)==1 for i in range(n))

def mob(n):
    out=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            out=-out
        p+=1
    return -out if n>1 else out

def ram(d,n): return sum(a*mob(d//a) for a in ds(gcd(d,n)))

for d,m,ell,nu,h,A in product((7,8,9,11,12,16,23),(35,65,77,143),
                               (-7,-1,0,3,8),(-5,1,2,7),(1,3),(-4,0,3)):
    if gcd(d,m*h)>1: continue
    us=[u for u in range(d) if gcd(u,d)==1]
    ie=F(0)
    zero=F(0)
    for a in ds(d):
        assert sorted(t*m%a for t in range(a))==list(range(a))
        ie+=mob(a)*int(ell%a==0)
        for u,t0 in product(us,range(a)):
            Tprime=nu*h*pow(u,-1,d)%d
            tau=(d//a)*t0
            T=Tprime+tau
            n=ell*(T+d*A)
            # This is the equality reached after the effective no-wrap cut.
            assert (n*pow(m,-1,d)*u-ell*pow(m,-1,d)*(nu*h+tau*u))%d==0
            counts[0]+=1
            if (nu*h+tau*u)%d==0:
                zero+=F(1,a)
                counts[1]+=1
    assert ie==int(gcd(ell,d)==1)
    assert zero==F(phi(d),d)*sum(ds(gcd(nu,d)))
    assert ram(d,nu*h*pow(m,-1,d))==ram(d,nu)
    counts[2]+=1

for d,nu,Q in product(range(2,58),range(1,24),(1,3,14,30)):
    if gcd(d,Q)>1: continue
    weight=F(phi(d),d)
    expr=F(0)
    for b in ds(gcd(nu,d)):
        j=d//b
        R=F(phi(b),b)
        for p in ds(j):
            if p>=2 and len(ds(p))==2 and b%p: R*=1-F(1,p)
        assert R==weight
        expr+=b*mob(j)*R
    assert expr==ram(d,nu)*weight
    counts[3]+=1

for m,s,ell1,hh,A0,z,y in product((19*23*29*31,),(19,23,29,31),
                 (-7,-1,1,5),(1,2,3),(2,5,7),(-2,1,3),range(-4,5)):
    assert (m//s)*z*y+hh*A0*ell1!=0
    counts[4]+=1

m1=[]
m2=[]
for z,s,q,b,g in product(*[(F(a),F(b)) for a,b in (
        ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
        ('.2899','.2903'),('0','.00275'))]):
    k=z+q+s-1
    m1.append(s/2+k-z/2-b/2)
    m2.append((q-s-z)/2+k-b/2)
    L=s-k
    J0=z-q+s  # upper envelope safely drops the nonpositive G exponent
    J1=L-F('.0006')
    assert J0<J1 and 2*s-F('.0230')-J1-b>J0
    counts[5]+=1
    assert m1[-1]+F('.0006')-J1/2<F('-.05')
    assert m1[-1]+F('.0006')+(J0-z+g)/4<F('-.05')
    counts[6]+=1
    assert m2[-1]+F('.0006')<=F('-.0054825')
    counts[7]+=1
assert max(m1)==F('.0128525')
assert max(m2)==F('-.0060825')
assert all(counts)
print("coherent line CRT/IE, Euler factors, carrier and exact corners",counts)
print("limiting relative linear bound",float(max(m2)+F('.0006')))
