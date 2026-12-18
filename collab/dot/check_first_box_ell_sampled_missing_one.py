#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as Q
from math import gcd

def d(n):
    return [i for i in range(1,n+1) if n%i==0]

def U(s):
    return list(map(Q,s.split()))

theta=Q(7,64)
tail=short=shortb=-1
for z,s,q,b in product(U(".28995 .29005"),U(".29989 .300185"),
                       U(".5624 .5625"),U("0 .0054")):
    F=z+s-q
    HK=z+s+q-1
    assert 2*s-b-2*z>=Q(".01428")
    assert F+b+HK+2*s-3*s<=Q("-.114315")
    E=q+(2-Q(5,2)+3*theta)*s+F/2-2*z+3*b/2
    tail=max(tail,E)
    J=F
    T=Q(".1462")
    assert J+T<2*s
    E=q+J/2-2*z-b/2+min(0,s-b+T-3*s/2)/2
    short=max(short,E)
    shortb=max(shortb,q+J/2-2*z-Q(".0038")/2)
assert tail==Q("-.047076796875")
assert short==Q("-.00552875")
assert shortb==Q("-.0054825")
assert Q(".5625")-2*Q(".28995")+Q(".0239")/2==Q("-.00545")

gram=0
for r in (3,5,7,11,13,17):
    for g in U("-.3 -.2 0 .25 .3"):
        exact=-g/((r+1)*(1-g*g))
        first=-g/(r+1)
        assert exact-first == -g**3/((r+1)*(1-g*g))
        # With l = sqrt{r} lambda and the sign fixed by -g, check the
        # raw coefficient and its square after multiplying by sqrt{r}.
        l=(r+1)*g
        lam2=l*l/r
        assert first == -l/(r+1)**2
        assert first*first*r == r*r*lam2/(r+1)**4
        gram+=1

rec=0
for r in (7,11,13):
    for n,k,A,u,v in product(range(1,7),range(1,18),(1,6,18),(1,2,3),(1,2,3,4,6)):
        if n%u or (A*k)%v or gcd(r,n*k*A*u*v)>1: continue
        vA=gcd(v,A); vk=v//vA; Ap=A//vA
        assert k%vk==0
        for D in d(gcd(n//u,Ap*r*(k//vk))):
            DA=gcd(D,Ap); D0=D//DA
            assert (k//vk)%D0==0
            prod0=(n//(u*D))*(k//(vk*D0))
            for v0 in d(gcd(Ap//DA, prod0)):
                y=r*(prod0//v0)
                assert y%r==0 and y%(r*r)!=0 and r in d(y)
                rec+=1
print(gram,rec,tail,short,shortb)
