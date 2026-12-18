#!/usr/bin/env python3
"""Exact signed local old lifts and normalized inverse Gram."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def mm(A,B):
    js=len(A[0]); ks=len(B[0]); Is=len(A)
    return tuple(tuple(sum(A[i][j]*B[j][k] for j in range(js))
                    for k in range(ks)) for i in range(Is))
def a(t): return ((t,0),(0,1))
def n(t): return ((1,t),(0,1))
def z(t): return ((t,0),(0,t))
def identity(d): return tuple(tuple(int(i==j) for j in range(d)) for i in range(d))
W=((0,1),(-1,0))
N=0
for p in (3,5,7,11,13,17,19):
    assert p*(p+1)>p
    for rho in (F(-2,p),F(-1,p),F(0),F(1,p),F(2,p)):
        tau=(1+F(1,p))*rho*rho-F(1,p)
        d=(1-tau)*(1+tau-2*rho*rho)
        assert d>0
        G=((1,rho,tau),(rho,1,rho),(tau,rho,1))
        H=tuple(tuple(F(y,d) for y in row) for row in (
              (1-rho*rho,-rho*(1-tau),rho*rho-tau),
              (-rho*(1-tau),1-tau*tau,-rho*(1-tau)),
              (rho*rho-tau,-rho*(1-tau),1-rho*rho)))
        assert mm(G,H)==identity(3)
        assert H[0][2]==H[0][0]/p
    for eps in (-1,1):
        rho=-F(eps,p)
        H=tuple(tuple(F(y,1-rho*rho) for y in row) for row in ((1,-rho),(-rho,1)))
        assert mm(((1,rho),(rho,1)),H)==identity(2)
        assert H[0][1]*eps==H[0][0]/p
    for c,r in product(range(1,p),range(-p+1,p)):
        if not r: continue
        L=mm(a(F(1,p)),mm(W,mm(n(c),a(p))))
        U=mm(a(r),L)
        K0=((-c,0),(p,-F(1,c)))
        assert mm(U,K0)==mm(n(-F(r,p*c)),a(r))
        K1=((-c,-1),(1,0))
        assert mm(mm(U,a(F(1,p))),K1)==a(F(r,p))
        K2=((-p*c,-1),(1,0))
        assert mm(mm(mm(z(p),U),a(F(1,p*p))),K2)==a(r)
        t=mm(z(r),mm(a(F(1,p)),mm(W,mm(n(F(c,r)),a(F(1,r))))))
        assert mm(U,a(F(1,p)))==t
        N+=1
S=tuple(map(F,(".147645",".147655")))
G=tuple(map(F,(".027200",".028250")))
for e,i,s,g in product((0,1),(0,1),S,G):
    q=(3+i+e)*s
    assert max(3*s,(2+i)*s+g)<=q
    assert ((5+i)*s+g)/2-q<0
assert max((7*s-1)/2+F(7,64)-s for s in S)==F("-.0214875")
print("normalized inverse Gram and signed old-lift cases:",N)
