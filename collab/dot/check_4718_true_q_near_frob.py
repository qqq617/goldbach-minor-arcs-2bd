#!/usr/bin/env python3
"""Finite exact checks for the true-Q near-difference Frobenius argument."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, lcm


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def true_samples(u,v,P):
    c=u*v*P
    vals=[]
    for ell,g in product(range(1,10),(1,2)):
        d=u-ell*g
        if prime(d) and gcd(d,c)==1:
            X=2*g*pow(d,-1,c)%c
            assert gcd(X,c)==1
            vals.append(X)
    assert len(set(vals))==len(vals)
    return c, vals


def inverse_fibers_and_compatibility():
    fibers=0
    compatible=0
    for c in (15,21,35,105):
        for D in range(-3*c,3*c+1):
            hist=Counter(D*pow(cp,-1,c)%c
                         for cp in range(c,3*c) if gcd(c,cp)==1)
            assert max(hist.values())<=2*gcd(D,c)
            fibers+=1
    records=[true_samples(*label) for label in product((19,23),(29,31),(5,7))]
    for (c,X),(cp,Xp) in product(records,repeat=2):
        if gcd(c,cp)!=1:
            continue
        n=c*cp
        B={(x*cp-y*c)%n for x,y in product(X,Xp)}
        assert len(B)==len(X)*len(Xp)
        D1=Counter((x-y)%c for x,y in product(X,repeat=2))
        D2=Counter((x-y)%cp for x,y in product(Xp,repeat=2))
        for D in {-1,0,1,*((x-y)%n for x,y in product(B,repeat=2))}:
            lhs=sum((x-D)%n in B for x in B)
            rhs=D1[D*pow(cp,-1,c)%c]*D2[-D*pow(c,-1,cp)%cp]
            assert lhs==rhs
            compatible+=1
    return fibers,compatible


def lcm_collisions():
    E=Counter()
    runs=0
    for l1,l2,l3,l4 in product(range(1,11),repeat=4):
        xs=(l1,l2,l3,l4)
        if Fraction(1,l1)+Fraction(1,l2)!=Fraction(1,l3)+Fraction(1,l4):
            continue
        D=lcm(*xs)
        assert D*D<=l1*l2*l3*l4
        assert all(D%l==0 for l in xs)
        E[D]+=1
        runs+=1
    return runs


def overlap_arithmetic():
    cases=0
    for K,a0,b in product((4,12,36,100),(1,3,7,35,143),(1,5,11,77)):
        assert (1+Fraction(K,a0))/b <= Fraction(2*K,min(K,a0*b))
        n=13*17
        if gcd(n,a0)!=1:
            continue
        for residue in range(0,n,11):
            hits=sum((residue+n*k)%a0==0 for k in range(K))
            assert hits<=1+Fraction(K,a0)
            cases+=1
    return cases


def corners():
    rows=[]
    for y,pi,eta,d,j in product((266975,267177),(498325,498527),
                                (61649,61851),(211499,215501),(0,1965)):
        q=pi+eta
        ell=d+j
        sig=q-ell
        h=y+sig+q-1000000
        f=y-ell
        v=pi-d
        rho=eta-j
        K=sig-h
        rows.append((y-sig,2*f-sig,sig+h-2*y,2*h-sig,v-K,K-2*rho))
    assert max(r[0] for r in rows)==-75331
    assert max(r[1] for r in rows)==-237119
    assert max(r[2] for r in rows)==-8839
    assert max(r[3] for r in rows)==3989
    assert min(r[4] for r in rows)==109773
    assert min(r[5] for r in rows)==48743
    assert Fraction(8839,2)-3989==Fraction(861,2)
    return len(rows)


if __name__=="__main__":
    print("fibers, CRT compatibilities:", *inverse_fibers_and_compatibility())
    print("LCM collisions, overlaps, vertices:",
          lcm_collisions(), overlap_arithmetic(), corners())

