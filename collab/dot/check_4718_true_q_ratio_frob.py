#!/usr/bin/env python3
"""Finite exact checks for the true-Q signed multiplicative-ray band."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def ray_fibers():
    runs=0
    for c,J in product((15,21,35,77,105),(5,11,22,42)):
        h=Counter()
        for a,b in product(range(1,J+1),range(-J,J+1)):
            if b and gcd(a,b)==1 and gcd(a*b,c)==1:
                h[b*pow(a,-1,c)%c]+=1
        assert max(h.values(),default=0)<=1+Fraction(7*J*J,c)
        runs+=len(h)
    return runs


def crt_compatibility():
    runs=0
    for c,cp in ((15,77),(21,55),(35,143)):
        n=c*cp
        assert gcd(c,cp)==1
        X=[i for i in range(1,11) if gcd(i,c)==1]
        Xp=[i for i in range(1,11) if gcd(i,cp)==1]
        B={(x*cp-y*c)%n for x,y in product(X,Xp)}
        assert len(B)==len(X)*len(Xp)
        Mc=Counter(x2*pow(x,-1,c)%c for x,x2 in product(X,repeat=2))
        Mcp=Counter(y2*pow(y,-1,cp)%cp for y,y2 in product(Xp,repeat=2))
        for a,b in product(range(1,13),range(-17,18)):
            if b==0 or gcd(a,b)!=1 or gcd(a*b,n)!=1:
                continue
            r=b*pow(a,-1,n)%n
            good=[B1 for B1 in B if r*B1%n in B]
            assert len(good)==Mc[r%c]*Mcp[r%cp]
            for B1 in good:
                B2=r*B1%n
                l0=B1*pow(a,-1,n)%n
                for shift in (-2,0,3):
                    lam=l0+shift*n
                    m,mp=a*lam,b*lam
                    assert (m%n,mp%n)==(B1,B2) and gcd(lam,n)==1
                    assert gcd(abs(m),abs(mp))==abs(lam)
                    assert a>0 and (m>0)==(lam>0)
            runs+=1
    return runs


def budgets():
    runs=0
    for C,K in product((15,77,140,300),(3,7,11)):
        for J in range(1,isqrt(C*K)+1):
            assert (1+Fraction(J*J,C))*(1+Fraction(K,J))<=4*K
            runs+=1
    vals=[]
    for y,pi,eta,d,j in product((266975,267177),(498325,498527),
                                (61649,61851),(211499,215501),(0,1965)):
        q=pi+eta
        sig=q-d-j
        h=y+sig+q-1000000
        vals.append((sig+h-2*y,2*h-sig,y+sig-(sig-h)))
    assert max(x[0] for x in vals)==-8839
    assert max(x[1] for x in vals)==3989
    assert min(x[2] for x in vals)>0
    assert Fraction(8839,2)-3989==Fraction(861,2)
    return runs,len(vals)


if __name__=="__main__":
    print("line fibers, CRT ratios, finite budgets & corners:",
          ray_fibers(),crt_compatibility(),budgets())

