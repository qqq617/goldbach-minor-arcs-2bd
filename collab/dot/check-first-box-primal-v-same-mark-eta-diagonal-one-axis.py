#!/usr/bin/env python3
"""Finite checks of same-e diagonal normalization, single-prime complete axis and frame."""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt
from random import Random


def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))


def ring_root(order):
    ell=order+1
    while not prime(ell):
        ell+=order
    primes=[p for p in range(2,order+1) if order%p==0 and prime(p)]
    for g in range(2,ell):
        z=pow(g,(ell-1)//order,ell)
        if all(pow(z,order//p,ell)!=1 for p in primes):
            return ell,z
    raise AssertionError(order)


def check_diagonal():
    rng=Random(20139)
    cells=0
    for e in range(2,18):
        ell,root=ring_root(e)
        ei=pow(e,-1,ell)
        for _ in range(13):
            x={m:rng.randrange(ell) for m in range(-25,32)}
            m0=rng.randrange(e)
            Y=[sum(w*pow(root,eta*m%e,ell) for m,w in x.items())%ell
               for eta in range(e)]
            Yc=[sum(w*pow(root,-eta*m%e,ell) for m,w in x.items())%ell
                for eta in range(e)]
            proj=sum(u*pow(root,-eta*m0%e,ell) for eta,u in enumerate(Y))*ei%ell
            assert proj==sum(w for m,w in x.items() if m%e==m0)%ell
            exact=sum(y*z for y,z in zip(Y,Yc))*ei**2%ell
            larger=sum(y*z for y,z in zip(Y,Yc))*ei%ell
            assert exact==ei*larger%ell
            assert larger==sum(w*z for m,w in x.items() for mm,z in x.items()
                               if (m-mm)%e==0)%ell
            cells+=1
    return cells


def check_axes():
    rng=Random(77825)
    axes=(2,3,5,7)
    count=selector=0
    for V in (11,121):
        # For the bigger V, use only two exact cells to keep the test quick.
        Q4=2*3*5*7
        Q=V*Q4
        mod,root=ring_root(Q)
        pows=[pow(root,i,mod) for i in range(Q)]
        units=[(x,pow(x,-1,Q)) for x in range(Q) if gcd(x,Q)==1]
        for b in axes:
            L=Q//b
            reduced=[(x,pow(x,-1,L)) for x in range(L) if gcd(x,L)==1]
            for _ in range(8 if V==11 else 1):
                kappa=rng.randrange(1,80)
                if rng.randrange(2): kappa*=b
                B=rng.choice((1,13,17,19,23))
                a=sum(pows[(b*kappa*x-B*y)%Q] for x,y in units)%mod
                bb=-sum(pows[b*(kappa*x-B*pow(b,-1,L)*y)%Q]
                        for x,y in reduced)%mod
                assert a==bb
                count+=1
        p,r,pp,rr=axes
        a,e=13,11
        for kappa in range(100):
            for ell in range(-19,20):
                for b in axes:
                    lhs=(b*kappa*a*e+ell*r*rr)%(p*pp)==0
                    if b in (p,pp):
                        op=(p*pp)//b
                        rhs=(ell%b==0 and (kappa*a*e+(ell//b)*r*rr)%op==0)
                    else:
                        op=(r*rr)//b
                        rhs=(kappa*a*e+ell*op)%(p*pp)==0
                    assert lhs==rhs
                    selector+=1
    return count,selector


def check_corners():
    R=lambda x:F(x,1000000)
    vals=[]
    for z in product((149950,150050),(259950,260050),(199815,200060),
                     (499950,500000),(62450,62500)):
        x,y,d,pi,eta=map(R,z)
        a=R(18000)
        n=x+y
        h=n+d+pi+eta-1
        f=n+d-pi-eta
        V=pi-d
        kk=V+3*d-n
        JJ=h+2*d-eta
        assert 2*d<kk<4*d and JJ<4*d
        assert 1+JJ+kk-2*(V+3*d)-d == 0
        vals.append((a+eta/2+h+d+(V+f-a)/2-3*n/2, eta-d))
    out=tuple(max(c) for c in zip(*vals))
    assert out==(R(-28380),R(-137315))
    return len(vals),tuple(float(x) for x in out)


if __name__=="__main__":
    print("exact original eta diagonal cells:",check_diagonal())
    print("CRT cusp axes and selector cells:",check_axes())
    print("frame:",check_corners())
