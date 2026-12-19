"""Exact numerical and modular checks for nontrivial-phase signed skew strip."""
from fractions import Fraction as F
from math import gcd
from itertools import product

AP=0
for N,f,t,X,nu,A,Z in product((5*7*11,7*11*13,11*13*17),
   (2,3,4),(3,5,7,11),(-9,-3,-1,1,3,8),(-5,-2,-1,1,3),(1,2,5,7),(1,5,7)):
    d=f*t
    if gcd(d,N*A*Z*nu)>1 or X%d==0:
        continue
    A0=A*nu*pow(Z,-1,d)%d
    for g in (1,5,7,11,13,17,35,77):
        if N%g:
            continue
        y=A0*g*X*pow(N,-1,d)%d
        assert (A*nu*X-Z*(N//g)*y)%d==0
        assert (Z*(N//g)*y-A*nu*X)%f==0
        assert (N//g)%1==0
        if abs(X)<N//g and gcd(A*nu,N//g)==1:
            assert A*nu*X-Z*(N//g)*y!=0
        AP+=1

S0,S1,W,EAT,F1,δ=map(F,('.299890','.300185','.29005','1.350','.1340','.100'))
base=(F('.0085')-F('.1340'))/2+F('.1500925')
for s0,s1 in ((0,2),(1,1)):
    n=8-s0
    maxY=2*W+EAT-n*S0+s1*S1-δ
    assert maxY<F('.032') and maxY<F1
    prev=2*W+EAT-n*S0+(s1-1)*S1-δ
    assert prev<0
    small=F1+W-2*δ-(s0+s1)*S0
    assert small==F('-.37573') and base+small/4==F('-.00659')
    large1=EAT+3*W-3*δ-(n+s0)*S0
    large2=2*W-2*δ-(s1+1+s0)*S0
    assert large1==F('-.47897') and large2==F('-.51957')
print('exact g-congruence and nonzero carrier checks:',AP)
