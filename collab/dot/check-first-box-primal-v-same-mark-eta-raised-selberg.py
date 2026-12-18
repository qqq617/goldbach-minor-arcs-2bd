#!/usr/bin/env python3
"""Exact raised-level Selberg CRT, divisor arrays and the actual correlated frame."""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt
from random import Random


def divisors(n):
    out=set()
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            out.update((d,n//d))
    return sorted(out)


def mu(n):
    d=2
    sign=1
    while d*d<=n:
        if n%d==0:
            n//=d
            sign=-sign
            if n%d==0:
                return 0
        d+=1
    return -sign if n>1 else sign


def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))


def root_order(C):
    ell=C+1
    while not prime(ell):
        ell+=C
    ps=[p for p in divisors(C) if prime(p)]
    for z in range(2,ell):
        t=pow(z,(ell-1)//C,ell)
        if all(pow(t,C//p,ell)!=1 for p in ps):
            return ell,t
    raise AssertionError(C)


def check_selberg():
    rng=Random(99186)
    checks=steps=nontrivial=missed_dA=0
    for b,s,d0,Z in ((2,3*5,3,49),(2,3*5,5,77),
                    (3,2*5,2,121),(3,2*5,5,77)):
        ss=s*d0
        L=b*ss
        C=ss*Z
        ell,root=root_order(C)
        powers=[pow(root,t,ell) for t in range(C)]
        us={q:[(x,pow(x,-1,q)) for x in range(q) if gcd(x,q)==1]
            for q in divisors(C)}
        def S(A,B,q):
            return sum(powers[(C//q*(A*x+B*y))%C] for x,y in us[q])%ell
        pz=next(p for p in divisors(Z) if prime(p) and L%p!=0)
        cases=[(pz,m,n) for m,n in ((pz,1),(pz,13),(pz*pz,17))]
        cases += [tuple(rng.randrange(1,350) for _ in range(3)) for _ in range(1500)]
        for A,m,n in cases:
            if gcd(A*m*n,L)!=1:
                continue
            sign=rng.choice((-1,1))
            lhs=S(A*n*pow(b,-1,C),sign*m,C)
            rhs=0
            for d in divisors(gcd(gcd(A*n,m),C)):
                dA=gcd(d,A)
                dn=d//dA
                assert n%dn==0 and gcd(dn,A//dA)==1 and gcd(d,L)==1
                prod=(m//d)*(n//dn)
                for ds in divisors(gcd(gcd(A//dA,prod),C//d)):
                    CC=C//(d*ds)
                    B=A//(dA*ds)
                    J=prod//ds
                    assert CC%ss==0 and gcd(CC,b)==1
                    assert gcd(B,L)==1 and A*n*m==(d*ds)**2*B*J
                    rhs+=d*ds*mu(ds)*S(B*pow(b,-1,CC),sign*J,CC)
                    steps+=1
                    nontrivial+=int(d*ds!=1)
                    missed_dA+=int(n%dA!=0)
            assert (lhs-rhs)%ell==0
            checks+=1
    assert nontrivial and missed_dA
    return checks,steps,nontrivial,missed_dA


def check_corners():
    R=lambda z:F(z,1000000)
    out=[]
    for ints in product((149950,150050),(259950,260050),(199815,200060),
                        (499950,500000),(62450,62500)):
        x,y,d,pi,eta=map(R,ints)
        a=R(18000)
        n=x+y
        h=n+d+pi+eta-1
        f=n+d-pi-eta
        V=pi-d
        K=V+3*d-n
        Y=h+2*d-eta
        theta=F(7,64)
        rel=a/2+eta/2+h+d+(V+f)/2-3*n/2
        out.append((rel,K+Y-5*d,F(1,2)-5*d,
                    (2*d-K)*(F(1,2)-theta)+(f-a)*theta,
                    (eta-h)/2+(2*d-eta)*theta))
    maxima=tuple(max(col) for col in zip(*out))
    assert maxima==(R(-28380),0,R(-499075),
                    F("-0.03184265625"),F("-0.0179534375"))
    return len(out),tuple(float(x) for x in maxima)


if __name__=="__main__":
    print("Selberg, steps, actual descents, n not a multiple of d_A:",check_selberg())
    print("corners:",check_corners())
