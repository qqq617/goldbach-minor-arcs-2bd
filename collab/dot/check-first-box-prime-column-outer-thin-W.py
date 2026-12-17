#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as F
from math import gcd
count=0
for u,r,A in ((11,17,20),(17,23,32),(23,31,42)):
    c=u*r
    assert gcd(c,A)==1
    Ds=[d for d in (7,11,13,17,19,23,29) if gcd(d,c)==1]
    for d,e,g,G,a,b in product(Ds,Ds,range(1,3),range(1,3),(-2,-1,1,2),(-2,-1,1,2)):
        W=a*g*e-b*G*d
        X=A*g*pow(d,-1,c)%c; Y=A*G*pow(e,-1,c)%c
        Delta=(a*X-b*Y)%c
        assert Delta==(A*W*pow(d*e,-1,c))%c
        if W==0: assert d==e and a*g==b*G
        if 0<abs(W)<min(u,r): assert gcd(Delta,c)==1
        if gcd(a*g,d)==1: assert e%d==(W*pow(a*g,-1,d))%d
        count+=1
opts=list(product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))))
diag=max(3*(z+s+q-1)-2*z for z,s,q in opts)
thin=max(3*(z+s+q-1)-z-s+F('.1319') for z,s,q in opts)
assert diag==F('-.121895') and thin==F('-.000130')
print(count,'exact congruence tests;',float(diag),float(thin))

axes = [max(2*(z+s-q)+5*(z+s+q-1)-2*z-s for z,s,q in opts),
        max(2*(z+s-q)+5*(z+s+q-1)-4*z for z,s,q in opts),
        max(5*(z+s+q-1)-2*z-s for z,s,q in opts)]
assert axes == list(map(F,('-.061140','-.341055','-.116610')))
def ramanujan(M, a):
    return sum(1 if a%M==0 else -1 for _ in [0]) if M==1 else (M-1 if a%M==0 else -1)
for u,r in ((11,17),(17,23),(23,31)):
    for W in range(-3*u*r,3*u*r+1):
        if gcd(W,u*r)==1: assert ramanujan(u,W)*ramanujan(r,W)==1
    for ell,ell2,g,g2,a,b in product(range(1,5),range(1,5),range(1,3),range(1,3),(-2,-1,1,2),(-2,-1,1,2)):
        d=u-ell*g; e=u-ell2*g2
        W=a*g*e-b*g2*d
        assert (W%u==0)==((b*ell-a*ell2)%u==0)
        if W%r==0: assert e%r==(b*g2*d*pow(a*g,-1,r))%r
        count+=1
print(count,'including nonunit checks and axes',*[float(x) for x in axes])
