#!/usr/bin/env python3
"""Exact d-in-B clock, v-inverse dividing actual B, and paired budget."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter
def main():
    kc=ki=0
    for d,b,A,w in product((3,5,7),(-5,-2,-1,1,3,5),range(-19,20),(1,2)):
        B=d*b; m=abs(d*B)
        seq=Counter(((d*t+w)*A)%m for t in range(abs(B)))
        if A%B==0:
            assert seq=={(w*A)%m:abs(B)}
            assert (F(w*A,d*B)-F(w*(A//B),d)).denominator==1
        else:
            assert len(seq)>1 and len(set(seq.values()))==1
            assert sum(seq.values())==abs(B)
            # This is one complete nontrivial coset subgroup of residues.
            assert len(seq)==abs(B)//gcd(abs(B),A)
        kc+=1
    q,P=13*17,19*23
    for d,b,k0,k1,m0 in product((3,5,7),(-2,-1,1,3),(-4,-1,2,5),(-6,-2,1,3),(-3,0,2)):
        B=d*b; mod=abs(d*B)
        U=(k0*pow(19,-1,mod)+k1*pow(23,-1,mod))%mod
        N0=k0*23+k1*19
        rho=B*m0+q*U
        N=rho*P-q*N0
        assert N%B==0
        assert (N//B-P*m0)%d==0
        A=(N*pow(q*P,-1,mod))%mod
        assert A%B==0 and (A//B-(N//B)*pow(q*P,-1,d))%d==0
        ki+=1
    ex=max((F(s)/2+F(h)-F(n))/2 for s,h,n in
           product((".29989",".300185"),("0",".0085"),(".28995",".29005")))
    assert ex==F('-.06567875')
    print("geometric shared clocks, actual B divisions",kc,ki)
    print("paired exponent",ex)
if __name__=='__main__':main()
