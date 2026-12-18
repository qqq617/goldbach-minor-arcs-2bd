#!/usr/bin/env python3
"""Exact arithmetic accompanying the common rational middle cusp."""
from fractions import Fraction as F
from math import gcd
from itertools import product
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                     for j in range(2)) for i in range(2))
def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mi(A):
    d=det(A)
    return ((F(A[1][1],d),F(-A[0][1],d)),(F(-A[1][0],d),F(A[0][0],d)))
def a(t): return ((t,0),(0,1))
def n(t): return ((1,t),(0,1))
def bn(t): return ((1,0),(t,1))
def z(t): return ((t,0),(0,t))
W=((0,1),(-1,0))
one=z(1)
def red(v,p):
    v=F(v)
    return v.numerator*pow(v.denominator,-1,p)%p
def matred(A,p):
    return tuple(tuple(red(v,p) for v in row) for row in A)
def divided(x,d): return F(x,d).denominator==1
nc=0
for p,R0,M in product((5,7,11,13),(9,16,17,25),(4,27,49,55)):
    q0=R0*M
    N=p*p*q0
    if gcd(p,q0)!=1 or gcd(R0,M)!=1: continue
    Q=p*p*R0
    B=pow(M,-1,Q);AQ=(1-M*B)//Q
    B0=pow(p*p*M,-1,R0);A0=(1-p*p*M*B0)//R0
    R=((Q,-B),(N,Q*AQ))
    Rz=((R0,-B0),(N,R0*A0))
    t=q0*pow(q0,-1,p)
    for c in range(1,p):
        w=mm(W,n(c))
        U=mm(mm(mm(n(t),bn(-t)),n(t)),n(t*c))
        assert matred(U,p)==matred(w,p)
        assert matred(U,q0)==one
        L=mm(a(F(1,p)),mm(U,a(p)))
        Lc=mm(a(F(1,p)),mm(w,a(p)))
        dd=mm(mi(Lc),L)
        assert all(F(v).denominator % p for row in dd for v in row)
        assert F(dd[1][0],p*p).denominator%p
        assert matred(L,q0)==one
        for J in (mm(R,mi(Rz)),mm(mi(Rz),R)):
            assert det(J)==p*p
            assert all(F(v).denominator==1 for row in J for v in row)
            assert divided(J[1][0],N)
        al=mm(mm(R,L),mi(R))
        assert all(gcd(F(v).denominator,q0)==1 for row in al for v in row)
        assert red(al[1][0],q0)==0 and det(al)==1
        CW=mm(Rz,mi(L))
        u=F(CW[0][0],R0); wden=F(CW[1][0],R0)
        assert u.denominator==wden.denominator==1
        u=int(u); wden=int(wden)
        assert gcd(u,wden)==1 and gcd(N,wden)==p*M
        assert N//gcd(N,wden*wden)==R0
        assert F(gcd(p*M,N//(p*M)),N)==F(p,N)
        for nn in [i for i in range(-p+1,p) if i]:
            v=F(c,nn*p)
            g=mm(a(F(1,p*p)),mm(W,n(v)))
            assert mm(a(nn),Lc)==mm(z(p*nn),mm(g,a(F(1,nn))))
            for eta in (-1,1):
                xi_sign = 1 if c % 2 else -1
                nu = xi_sign*nn
                l0 = eta*xi_sign*c
                T = nu*pow(l0 % p,-1,p)%p
                assert red(F(c,nn),p)==eta*pow(T,-1,p)%p
        nc+=1
S=tuple(map(F,(".147645",".147655")))
G=tuple(map(F,(".027200",".028250")))
assert max((7*s-1)/2-F(".017400") for s in S)==F("-.0006075")
assert max((2+i)*s+g+s-(5+i)*s for s,g,i in product(S,G,(0,1)))<0
assert max(3*s-(5+i)*s for i,s in product((0,1),S))<0
print("exact rational middle cusp and sign cases",nc)
