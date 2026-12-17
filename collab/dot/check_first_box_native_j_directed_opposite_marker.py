#!/usr/bin/env python3
"""Exact marker, lift, phase and geometry tests for the directed native J cut."""
from fractions import Fraction as F
from itertools import product
from math import gcd

poisson = phase = prog = small = 0
for c,b,p0,j0,P,s in ((101*103,35,7,5,13,47),
                     (107*109,52,13,4,17,53),
                     (113*127,55,11,5,17,59)):
    H=8000
    for w,z in product((19,23,29,31,37,41), (-11,-2,-1,1,3,13)):
        if gcd(P*w*z,b*c)!=1:
            continue
        y=P*z
        X0=w*y%c
        assert X0 and X0==(P*w*z)%c
        for gamma in range(b):
            if gamma%p0==0:
                continue
            assert F(-H*y,b*c)==F(-H*P*z,b*c)
            assert (F(-gamma*w*y*pow(c,-1,b),b)
                    -F(-gamma*P*w*z*pow(c,-1,b),b)).denominator==1
            assert F(H,b)==F(H*P,b*P)
            assert ((gamma*P*w)%b)%p0!=0
            poisson+=1

    for v0,w,a,a1 in product((19,23,29),(37,41,43), range(-15,16),range(-18,19)):
        if not a*a1 or a%p0==0 or a1%p0==0 or gcd(v0*w*P,b*c)!=1:
            continue
        delta=a*w-a1*v0
        if delta%b:
            continue
        M=b*c
        A=a*pow(P*v0,-1,M)-a1*pow(P*w,-1,M)
        assert A%b==0
        x0=7
        X=x0*pow(P,-1,c)%c
        assert (F(A*x0,M)-F((delta//b)*X*pow(v0*w,-1,c),c)).denominator==1
        phase+=1

    for a0,L in product(range(j0),(j0,b)):
        # The two digit progressions are the full tail class and CRT's p0-axis.
        if L==b:
            assert len([a for a in range(b) if a%j0==a0 and a%p0==0])==1
            prog+=1
        for j1,y in product(range(1,7),(-2,-1,1,2)):
            if abs(y)*H>c*L or gcd(L*P*s*j1*y,c)!=1:
                continue
            X0=(j1*y*b*s*P*pow(L,-1,c))%c
            XX=(L*X0*pow(b*s*P,-1,c))%c
            center=lambda x:(x+c//2)%c-c//2
            assert center(XX)==j1*y
            assert 0<abs(P*j1*y)<c/2
            assert center(L*X0*pow(b*s,-1,c))==P*center(XX)
            assert center(L*X0*pow(b*s,-1,c))%P==0
            small+=1
assert min(poisson,phase,prog,small)>0

exps=[F(-9)]*10
corners=0
for n,r,ell,lam,tail,q in product(*[tuple(map(F,s.split())) for s in (
   ".25995 .26005",".29989 .300185",".199815 .20006",
   ".06245 .0625","0 .00262",".5624 .5625")]):
    h=n+r+lam+q-1
    sig=r+lam
    C0=n+r
    V=r+tail
    base=h-sig+r/2
    shape=V+2*sig+h-lam-2*C0
    markshape=3*r+h+lam-2*C0
    xs=(base+max(0,shape)/2,shape,lam+h-V,lam+h-sig,
        base+5*tail+max(0,markshape)/2,
        base-lam+4*tail+max(0,markshape)/2,
        base-lam+3*tail,
        3*h/2-lam/2-n+7*tail/2,
        2*h-sig-lam,h+lam-n)
    assert shape==2*r+2*lam+q-1-n+tail
    assert markshape==2*r+2*lam+q-1-n
    exps=list(map(max,exps,xs))
    corners+=1
assert exps==list(map(F,("-.0121375",".03054","-.05245","-.11495",
                        "-.0003475","-.0654675","-.0819475","-.0042775",
                        "-.054715","-.012315")))
print("Poisson coefficient identities:",poisson,"lift phase reductions:",phase,
      "tail CRT progressions:",prog,"small centered equalities:",small)
print("corners:",corners,"relative/shape exponents:",*[str(x) for x in exps])
