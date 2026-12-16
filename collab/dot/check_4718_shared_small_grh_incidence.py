#!/usr/bin/env python3
"""Audit 47.18 GRH-incidence reduction: only finite algebra and exponents."""
import cmath
from fractions import Fraction as F
from itertools import product
from math import gcd, pi


def primes(n):
    return [p for p in range(2,n) if all(p%d for d in range(2,int(p**.5)+1))]


def ep(n,q):
    return cmath.exp(2j*pi*(n%q)/q)


def close(a,b):
    assert abs(a-b)<1e-7,(a,b)


def check_character_parseval():
    n=0
    for factors in ((5,),(7,),(13,),(5,7),(7,11),(5,13)):
        c=1
        logs=[]
        for p in factors:
            c*=p
            gen=next(g for g in range(2,p)
                     if len({pow(g,k,p) for k in range(p-1)})==p-1)
            logs.append({pow(gen,k,p):k for k in range(p-1)})
        U=[x for x in range(c) if gcd(x,c)==1]
        P=[p for p in primes(32) if gcd(p,c)==1]
        for seed in range(1,7):
            E={y for y in U if (y*y+seed*y+1)%13<4}
            M={x:sum(x*pow(p,-1,c)%c in E for p in P) for x in U}
            mean=F(len(E)*len(P),len(U))
            close(sum(M.values()),len(U)*mean)
            lhs=sum(float(M[x]-mean)**2 for x in U)
            rhs=0.
            for ks in product(*[range(p-1) for p in factors]):
                if not any(ks): continue
                def ch(x):
                    z=1
                    for p,k,d in zip(factors,ks,logs):
                        z*=ep(k*d[x%p],p-1)
                    return z
                rhs+=abs(sum(ch(p) for p in P))**2*abs(sum(ch(y) for y in E))**2/len(U)
            close(lhs,rhs)
            n+=1
    return n


def check_denominator_reduction():
    n=0
    for c,p,v in product((17*19,19*23),(5,7,11),(13,17,29)):
        if gcd(p*v,c)>1: continue
        for a,x in product(range(-30,31),range(c)):
            if gcd(x,c)>1: continue
            ax=a*x*pow(p*v,-1,c)%c
            assert ax==a*(x*pow(p,-1,c)%c)*pow(v,-1,c)%c
            if a%p==0:
                assert ax==(a//p)*x*pow(v,-1,c)%c
            n+=1
    return n


def check_powers():
    maxima=[-10**9]*5
    n=0
    for y,pi_,e,d,j in product((266975,267177),(498325,498527),
                                (61649,61851),(211499,215501),(0,1965)):
        q=pi_+e
        L=d+j
        sig=q-L
        h=y+sig+q-1000000
        R=e-j
        f=y-L
        gap=2*h-sig
        estimates=(y+F(3*sig,2)+3*q-2500000+10000,
                   gap-19000,gap-f+19000,
                   gap-R+2*19000,gap-2*R+19000)
        maxima=[max(x,z) for x,z in zip(maxima,estimates)]
        n+=1
    # Independently treating min R and max gap for the last two gives conservative
    # printed budgets; correlated endpoints can only improve them.
    assert maxima[0]==F(-36741,2)
    assert maxima[1]==-15011 and maxima[2]==-32689
    assert maxima[3]<=-17695 and maxima[4]<=-96379
    return n,list(map(str,maxima))


if __name__=="__main__":
    print("multiplicative incidence Parseval cases:",check_character_parseval())
    print("conditional p denominator reductions:",check_denominator_reduction())
    print("exact corners in millionths:",check_powers())

