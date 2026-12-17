#!/usr/bin/env python3
from fractions import Fraction
from itertools import product
from math import gcd

forward=combined=shared_u=shared_g=nonunit_a=fourier=0
for r,rp in ((3,5),(5,7),(7,11)):
    P=r*rp
    for u,g,A,ell in product(range(2,32),range(1,r),range(2,21,2),range(-5,8)):
        if gcd(A,P)!=1: continue
        d=u-g*ell
        if gcd(d,P)!=1: continue
        c=u*P
        gs=pow(g,-1,P)
        for x in range(1,u):
            if gcd(x,u)!=1 or (ell*x+A)%u: continue
            lifts=[]
            J=[]
            for q in (r,rp):
                B=u*pow(g,-1,q)-ell
                assert (B*x-A)%u==0
                j=(-(B*x-A)//u*pow(B,-1,q))%q
                Y=x+u*j
                assert gcd(Y,u*q)==1 and (B*Y-A)%(u*q)==0
                assert (d*Y-A*g)%(u*q)==0
                assert (d*x-A*g)%u==0
                D=(d*x-A*g)//u
                assert (D+d*j)%q==0
                if gcd(g,u)==1:
                    assert (B*Y-A)%(u*q)==0 if (d*Y-A*g)%(u*q)==0 else False
                J.append(j)
                lifts.append(Y)
                forward+=1
            j=J[0]+r*((J[1]-J[0])*pow(r,-1,rp)%rp)
            X=x+u*j
            assert gcd(X,c)==1 and X%(u*r)==lifts[0] and X%(u*rp)==lifts[1]
            L0=(u*gs-A*pow(X,-1,c))%c
            assert (ell-L0)%c==0
            assert (d*X-A*g)%c==0
            for k in (-7,-1,1,8):
                rhs=Fraction(A*k*pow(X,-1,c),c)+Fraction(k*pow(P,-1,g),g)
                lhs=Fraction(-k*L0,c)+Fraction(k,g*P)
                assert (lhs-rhs).denominator==1
                fourier+=1
            combined+=1
            shared_u+=int(gcd(u,P)>1)
            shared_g+=int(gcd(g,u)>1)
            nonunit_a+=int(gcd(A,u)>1 and gcd(g,u)>1)

reverse=unit_equivalence=0
for r,rp in ((3,5),(5,7),(7,11)):
    P=r*rp
    for u,g,A in product(range(2,13),range(1,r),range(2,11,2)):
        if gcd(A,P)!=1: continue
        c=u*P
        for X in range(1,c):
            if gcd(X,c)!=1: continue
            ell=(u*pow(g,-1,P)-A*pow(X,-1,c))%c
            x=X%u
            d=u-g*ell
            assert gcd(d,P)==1 and (ell*x+A)%u==0
            for q in (r,rp):
                assert ((u*pow(g,-1,q)-ell)*X-A)%(u*q)==0
            reverse+=1
            if gcd(g,u)==1:
                for shift in (-2,-1,0,1,2):
                    E=ell+shift
                    d0=u-g*E
                    assert ((d0*X-A*g)%c==0)==(((u*pow(g,-1,P)-E)*X-A)%c==0)
                    unit_equivalence+=1

centers=0
for u,r,s in product(range(2,21),(3,5,7),(5,7,11)):
    if s==r or gcd(s,u)!=1: continue
    c=u*r
    for X in range(1,c):
        if gcd(X,c)!=1: continue
        x=X%u
        j0=(X-x)//u
        j=j0+r*((-(X)*pow(u*r,-1,s))%s)
        js=-x*pow(u,-1,s)%s
        assert (x+u*j)%s==0 and (x+u*js)%s==0
        theta=Fraction(X*pow(s,-1,c),c)
        for left,right in ((theta,Fraction(x+u*j,u*r*s)),
                           (r*theta,Fraction(x+u*js,u*s)),
                           (s*theta,Fraction(X,u*r)),
                           (r*s*theta,Fraction(x,u))):
            assert (left-right).denominator==1
            centers+=1

margins=[-10**9,-10**9]
for offs in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(x+y for x,y in zip((146161,147033,147325,499179,60769,147650),offs))
    nu=a+b+c; q=pi+eta
    h=nu+q+s-1000000; f=nu-q+s
    margins=list(map(max,zip(margins,(2*h-3*s, f+2*h-nu-2*s))))
assert max(margins)<0 and shared_u and shared_g and nonunit_a
print("lifts, merged states, with p|u, with (g,u)>1, and simultaneous nonunit A:",forward,combined,shared_u,shared_g,nonunit_a)
print("Fourier phase, reverse lifts, digit progression identities:",fourier,reverse,centers,unit_equivalence)
print("Physical right overlaps in integer millionths:",margins)
