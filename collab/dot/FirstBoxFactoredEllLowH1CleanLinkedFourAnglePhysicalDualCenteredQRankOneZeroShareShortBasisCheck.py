"""Finite real-shift/sign, lattice basis and exact h,a line checks."""
from itertools import product
from fractions import Fraction as F
from math import gcd

shift=0
for N, d, c, Z in product((35,77,143),(2,3,4,6),(1,2,3),(-4,-1,1,2,6)):
    if gcd(N,d)>1:
        continue
    for A0 in range(1,d):
        if gcd(A0,d)>1:
            continue
        for u,n,m in product(range(N),(-2,-1,0,1,2),(-1,0,2)):
            X=u-n*N
            R=-m*N-c*Z*u
            assert (R+c*Z*X)%N==0
            original=-F(A0*u*pow(d,-1,N),N)+F(A0*X,d*N)
            transformed=F(A0*X*pow(N,-1,d),d)
            assert (original-transformed).denominator==1
            shift+=1

basis=hits=0
for N,d,c,Z,x0,k in product((35,77,143),(3,4,6),(1,2,3),(-3,0,1,4),
                             (-6,-2,-1,1,2,5),(-5,-2,-1,1,2,5)):
    if gcd(N,d)>1:
        continue
    X=d*x0
    if gcd(k,X)>1:
        continue
    R=N*k-c*Z*X
    X2=pow(k,-1,abs(X))
    k2=(k*X2-1)//X
    R2=N*k2-c*Z*X2
    assert R*X2-R2*X==N and gcd(R,d)==1
    assert (X2*pow(N,-1,d)-pow(R,-1,d))%d==0
    basis+=1
    for a,h in product((-4,-2,-1,1,2,4),(-3,-1,0,1,3)):
        A0=1
        if (d*h-A0-d*a*c*Z)%N==0:
            C=x0*(d*h-A0)+a*R
            assert C%N==0
            if abs(C)<N:
                assert C==0
            hits+=1
print('canonical reciprocity, exact basis, common line:',shift,basis,hits)
