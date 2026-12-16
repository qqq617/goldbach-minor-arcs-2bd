#!/usr/bin/env python3
"""Exact cyclic representatives, actual CRT slots, and near-Frobenius margins."""
from fractions import Fraction
from itertools import product
from math import gcd


def cyclic_rep_and_crt():
    rep_count=0
    compatibility_count=0
    for c,cp in ((15,77),(35,143),(77,221)):
        n=c*cp
        assert gcd(c,cp)==1
        X=[a for a in range(1,min(c,13)) if gcd(a,c)==1]
        Xp=[a for a in range(1,min(cp,17)) if gcd(a,cp)==1]
        B={(x*cp-y*c)%n for x,y in product(X,Xp)}
        assert len(B)==len(X)*len(Xp)
        for D in range(-3*n,3*n+1):
            delta=(D+n//2)%n-n//2
            j=(D-delta)//n
            assert -n<2*delta<=n and delta+n*j==D
            assert D%n==delta%n
            rep_count+=1
        for delta in range(-15,16):
            expected=sum((x-y)%c==delta*pow(cp,-1,c)%c
                         for x,y in product(X,X))*sum(
                (x-y)%cp==-delta*pow(c,-1,cp)%cp for x,y in product(Xp,Xp))
            for j in (-4,-1,0,1,4):
                D=delta+j*n
                assert sum((b-D)%n in B for b in B)==expected
                compatibility_count+=1
    return rep_count,compatibility_count


def marked_lifts():
    n=17*19*23
    rows=0
    for B,K,delta,a in product((1,100,143,411),(6,12,23),
                              (0,1,-10,47),(5,7,5*7,31,31*5)):
        assert gcd(B,n)==1 and gcd(a,n)==1
        for km in range(7):
            m=B+n*km
            if m%a:
                continue
            js=[j for j in range(-K,K+1) if (m-delta-j*n)%a==0]
            assert all(j%a==delta*(-pow(n,-1,a))%a for j in js)
            assert len(js)<=1+Fraction(2*K,a)
            if a>2*K:
                assert len(js)<=1
            if delta==0 and a>K:
                assert js==[0]
            rows+=1
    return rows


def budgets():
    rows=[]
    for y,pi,eta,d,j in product((266975,267177),(498325,498527),
                                (61649,61851),(211499,215501),(0,1965)):
        q=pi+eta
        sig=q-d-j
        h=y+sig+q-1000000
        kl=sig-h
        rows.append((pi-d-kl,kl-2*(eta-j),sig+h-2*y,2*h-sig,
                     y+sig-kl))
    assert min(r[0] for r in rows)==109773
    assert min(r[1] for r in rows)==48743
    assert max(r[2] for r in rows)==-8839
    assert max(r[3] for r in rows)==3989
    assert min(r[4] for r in rows)>0 # C/K has positive power
    assert Fraction(8839,2)-3989==Fraction(861,2)
    return len(rows)


if __name__=="__main__":
    print("cyclic reps, CRT compatibilities:", *cyclic_rep_and_crt())
    print("marked lifts, corners:", marked_lifts(),budgets())

