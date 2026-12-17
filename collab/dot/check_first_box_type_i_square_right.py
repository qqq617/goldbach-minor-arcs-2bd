#!/usr/bin/env python3
"""Square-divisor cut for true fixed-rho Type I samples."""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt
def sq_part(n):
    k,full=1,1
    for p in range(2,n+1):
        e=0
        while n%p==0:
            e+=1;n//=p
        if e:
            k*=p**(e//2)
            if e>=2: full*=p**e
    assert full<=k**3 and full%k**2==0
    return k
def finite():
    square,native=0,0
    for M in (5,13,40,135,500,1000,2000):
        vals=[sq_part(n) for n in range(M,2*M+1)]
        for B in range(1,isqrt(2*M)+1):
            a=sum(k>=B for k in vals)
            b=sum((2*M)//(k*k)-(M-1)//(k*k) for k in range(B,isqrt(2*M)+1))
            assert a<=b
            square+=1
    for u,R in product((17,19,23,29),range(5,25)):
        if gcd(u,R)>1: continue
        c=u*R
        seen={}
        for d in (13,17,19,23,29,31):
            if d>=u or gcd(d,c)>1: continue
            for g in range(1,4):
                if (u-d)%g or gcd(g,c)>1: continue
                l=(u-d)//g
                if gcd(l,u)>1: continue
                x=g*pow(d,-1,c)%c
                assert gcd(x,c)==1
                assert x not in seen
                seen[x]=(d,g,l)
                native+=1
    return square,native
def powers():
    xs=[]
    for q,n,p in product(map(F,(".5624",".5625")),map(F,(".28995",".29005")),map(F,(".262265",".26306"))):
        sigma=q-p;h=2*q+n-p-1;B=F(".0022")
        xs.append(((2*h-sigma-3*B)/4,(3*h-2*n-3*B)/4))
    z=tuple(max(a) for a in zip(*xs))
    assert max(z)<0
    return z
if __name__=="__main__":
    print("Square-count and true injection records:",finite())
    print("Linear maxima (fourth root):",tuple(map(float,powers())))
