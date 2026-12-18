#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random

def ds(n):
    return [d for d in range(1,n+1) if n%d==0]

def p(x): return Q(str(x))
rng=Random(20261218)
ct0=ct1=ct2=ct3=0
for _ in range(50000):
    A=rng.randrange(2,700); r=127
    n=rng.randrange(1,r); k=rng.randrange(1,360)
    u=rng.choice(ds(n)); v=rng.choice(ds(k))
    if gcd(A,u*v*r)>1 or k%r==0: continue
    anr=n//u; kr=k//v
    D=rng.choice(ds(gcd(anr,A*r*kr)))
    for version in (0,1):
        a=gcd(A,k if version==0 else n*k)
        an=1 if version==0 else gcd(a,n)
        ak=a//an
        assert anr%an==0 and kr%ak==0
        assert gcd(a,r)==1
        DA=gcd(D,A*an); DX=D//DA
        assert (anr//an)%DX==0 and kr%DX==0
        G=gcd(D*D,A*a)
        f=A*a//G
        P=r*anr*kr//a
        assert P%(D*D//G)==0
        x=P//(D*D//G)
        assert x*f==A*r*anr*kr//(D*D) and x%r==0
        j=rng.choice(ds(gcd(f,x)))
        assert (f//j)*(x//j)==(x*f)//(j*j) and x//j%r==0
        if version: ct1+=1
        else: ct0+=1

for w in range(1,65):
    for B3 in range(-20,21):
        g=gcd(w,B3)
        for u in range(-10,11):
            if not u: continue
            expected=[r for r in range(25,52) if (r*B3+u*67)%w==0]
            if u%g:
                assert not expected
            else:
                M=w//g
                t=(-u//g*67*pow(B3//g,-1,M))%M
                assert expected==[r for r in range(25,52) if r%M==t]
            ct2+=1

for T in range(10,95):
    for w in range(1,2*T+1):
        N=sum(k%w==0 for k in range(T,2*T))
        assert N<=2*Q(T,w)
        ct3+=1

mx=-1; fixed=-1; tail=1
alpha=p(".1684")
for z,s,q,b in product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),
                       map(Q,(".5624",".5625")),map(Q,("0",".0054"))):
    H=z+s+q-1; F=z+s-q
    assert H<alpha<s and F+b+H-alpha>0
    E=q+F/2-2*z-b/2+(F+b+H-alpha)/2+(H-alpha)/2
    assert E==2*s+q-1-alpha
    mx=max(mx,E)
    fixed=max(fixed,z-s+b/2)
    tail=min(tail,2*s-2*z-b)
assert (mx,fixed,tail)==(p("-.00553"),p("-.00714"),p(".01428"))
print(ct0,ct1,ct2,ct3,mx,fixed,tail)
