#!/usr/bin/env python3
"""Exact two-middle-cusp unit gate and exponent endpoints."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                for j in range(2)) for i in range(2))
def mi(A): return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def n(t): return ((1,t),(0,1))
def bn(t): return ((1,0),(t,1))
def U(p,q,c):
    t=q*pow(q,-1,p)
    return mm(mm(mm(n(t),bn(-t)),n(t)),n(t*c))
def passing(p,q,U1,U2,mat):
    Dm=((mat[0][0],p*mat[0][1]),(F(mat[1][0],p),mat[1][1]))
    B=mm(mi(U1),mm(Dm,U2))
    return (all(F(z).denominator==1 for row in B for z in row)
             and B[0][1]%p==0 and B[1][0]%(p*q)==0)
N=D=0
for p,q in ((3,2),(3,4),(5,2),(5,3),(7,4)):
    for c1,c2 in product(range(1,p),repeat=2):
        U1,U2=U(p,q,c1),U(p,q,c2)
        for z in (-1,1):
            for b in (-2,0,3):
                assert passing(p,q,U1,U2,((z,b),(0,z)))==(c1==c2)
                D+=1
        for d0 in (1,2,p,p+1,2*p,p*p):
            d=q*d0; c=p*d
            seen=set()
            for u in range(1,c):
                if gcd(u,c)!=1: continue
                A=pow(u,-1,c)
                B=(A*u-1)//c
                mat=((A,B),(c,u))
                gate=(d-c2*u+c1*A)%p==0
                assert passing(p,q,U1,U2,mat)==gate
                if gate: seen.add(u%p)
                N+=1
            assert len(seen)<=2
            if c%(p*p)==0:
                for u,h in product(range(1,p),range(p)):
                    assert (u+h*(c//p))%p == u
S=tuple(map(F,(".147645",".147655")))
G=tuple(map(F,(".027200",".028250")))
E=max(3*g+(F(i,2)-2)*s for s,g,i in product(S,G,(0,1)))
assert E==F("-.1367175")
E=max((7*s-1)/2-g/2-F(".003800") for s,g in product(S,G))
assert E==F("-.0006075")
print("CRT cases",N,"zero-modulus cases",D,"relative H",E)
