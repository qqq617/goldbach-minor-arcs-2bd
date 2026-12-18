#!/usr/bin/env python3
"""Finite second Poisson, signed CRT, omitted local residue and exact corner checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random
R=Random(478401145)

def inv(a,m):
    m=abs(m)
    return pow(a,-1,m) if m>1 else 0

def same(x,y):
    return (x-y).denominator==1

primes=[3,5,7,11,13,17,19,23]
cnt=0
rc=0
for _ in range(10000):
    r,s,t1,t2=R.sample(primes,4)
    n0=R.choice([m for m in range(1,38) if gcd(m,r*s*t2)==1])
    n=t1*n0
    Q=s*n
    P=s*t2
    A=R.choice([v for v in range(1,200) if gcd(v,r*s*t1*t2)==1])
    k=R.choice([j for j in range(-30,31) if j and gcd(j,Q*P*r)==1])
    xi=R.randrange(-40,41)
    nu=R.randrange(-40,41)
    b=n*inv(t2,k)%abs(k)
    for I, br in ((1,0),(r,0),(r,n*inv(t2,r)%r)):
        left=F(nu*inv(I*Q,k)*b,k)-F(nu,k*I*P)
        if I>1:
            left+=F(nu*inv(k*Q,I)*br,I)
        if I==1:
            right=-F(nu*inv(k,P),P)
        elif br==0:
            right=-F(nu*inv(k,I*P),I*P)
        else:
            right=-F(nu*inv(k*I,P),P)
        assert same(left,right)
        y=R.choice([v for v in range(1,min(Q,100)) if gcd(v,Q)==1])
        z0=k*I*y%Q
        a1=(nu*inv(k*I,Q)*z0+xi*A*k*inv(r*t2*z0,Q))%Q
        a2=(nu*y+xi*A*inv(r*t2*I*y,Q))%Q
        assert a1==a2
        NN=abs(k)*I*Q
        x=(b*I*Q*inv(I*Q,k)+y*abs(k)*I*inv(abs(k)*I,Q))%NN
        if I>1:
            x=(x+br*abs(k)*Q*inv(abs(k)*Q,I))%NN
        assert (x-b)%abs(k)==0 and (x-y)%Q==0
        if I>1: assert (x-br)%I==0
        freq=(1 if k>0 else -1)*nu
        crt=F(nu*b*inv(I*Q,k),k)+F(nu*y*inv(k*I,Q),Q)
        if I>1: crt+=F(nu*br*inv(k*Q,I),I)
        assert same(F(freq*x,NN),crt)
        cnt+=1
    beta=n*inv(t2,s)%s
    assert same(F(xi*A*k*inv(r*t2*n*beta,s),s),F(xi*A*k*inv(r*n*n,s),s))
    rc+=1

T=1_000_000
theta=F(7,64)
points=list(product((F(147645,T),F(147655,T)),(F(27200,T),F(28250,T)),(0,1)))
budget=[]
z0=[]
gap=[]
for sig,g,i in points:
    u=(1-sig-g)/2
    x=3*sig
    v=F(145000,T)
    budget.append(F(1,2)*sig+(x+v)/2-g-u-F(i,2)*sig+theta/2)
    z0.append(F(1,2)+(x+v)/2-3*sig-g-u-F(i,2)*sig)
    AY=8*sig-1
    BY=4*sig-2*v
    LY=4*sig-x
    gap.append(AY/4+BY/4+LY/2+z0[-1])
assert max(budget)==F(-17275,T)
assert max(z0)==F(-88745,T)
assert min(gap)==F(31165,T)
assert F(145000,T)<F(147645,T)
print(cnt,"second signed CRT and k-phase cases,",rc,"untreated s-root phase checks; budgets:",max(budget),max(z0),min(gap))
