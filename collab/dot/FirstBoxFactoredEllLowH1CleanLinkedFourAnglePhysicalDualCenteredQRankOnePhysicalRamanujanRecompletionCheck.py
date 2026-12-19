#!/usr/bin/env python3
"""Exact joint recompletion congruences, phases, and primitive nonunit checks."""
from fractions import Fraction as F
from math import gcd
from itertools import product

def ds(n):return [e for e in range(1,n+1) if n%e==0]
def e(x):return x%1
def crt(x,U,y,V):return (x+U*((y-x)*pow(U,-1,V)%V))%(U*V)

bijections=phases=units=radial=mods=0
for R,f,Z in ((35,6,-3),(77,10,5),(143,21,-4),(55,6,17)):
    for d in ds(R):
        for xi in range(-9,10):
            for r in range(-R,R+1):
                allowed=gcd(r,f)==1 and (r+f*Z*xi)%(R//d)==0
                if allowed:
                    s=(-r*pow(R,-1,f))%f
                    assert gcd(s,f)==1
                    n=F(r+f*Z*xi+R*s,f*(R//d))
                    assert n.denominator==1
                    assert F(n,d)-F(Z*xi,R)-F(s,f)==F(r,f*R)
                    bijections+=1
                if gcd(r,f)>1: assert not allowed
            for p in ds(R):
                if p<2 or any(p%b==0 for b in range(2,p)):continue
                tags={e(F(j*xi,p)) for j in range(p)}
                assert len(tags)==(1 if xi%p==0 else p)
                units+=1

for p,U,V in ((5,7,11),(7,5,11),(11,5,7)):
    Q=p*U;Qp=p*V;P=U*V;N=p*P
    for z,zp in ((-1,2),(2,-1),(0,1),(1,0)):
        X1,R1=1,-crt(z,U,zp,V);X2,R2=0,P
        lp=[(R+z*X)*pow(z-zp,-1,p)%p for X,R in ((X1,R1),(X2,R2))]
        for s1,s2,xi,xip,d,A0 in product((-2,0,3),range(Qp),(-3,-1,1,4),(-2,1,3),(6,10,12),(1,2)):
            if gcd(d,N)>1:continue
            t1,t2=[crt(X*s2*pow(U,-1,V),V,L*s2*pow(U,-1,p),p)
                   for X,L in zip((X1,X2),lp)]
            uh=F(-(R2*t1-R1*t2),V);uu=F(-(X1*t2-X2*t1),V)
            assert (uh-z*uu)%Q==0 and (uh+s2-zp*uu)%Qp==0
            dy=F(A0*N*pow(N,-1,d),d)
            x=F(xi,Qp)*(dy+s2)+F(xip,Q)*(-dy-s1)
            target=F(s2*xi,Qp)-F(s1*xip,Q)+F(A0*pow(N,-1,d)*(U*xi-V*xip),d)
            assert e(x)==e(target)
            assert e(target-F(s2*xi,Qp)+F(s1*xip,Q))==e(F(A0*(xi*pow(Qp,-1,d)-xip*pow(Q,-1,d)),d))
            phases+=1
            if gcd(xi,Qp)==gcd(xip,Q)==1:
                w=U*xi-V*xip
                assert gcd(w,U*V)==1
                mods+=1

for f,r0,k,xi0 in product((6,10,15,21),range(-8,9),range(-6,7),range(1,8)):
    if gcd(r0,f)>1: assert gcd(k*r0,f)>1
    assert (gcd(k*r0,f)==1)==(gcd(k,f)==1 and gcd(r0,f)==1)
    radial+=1

for C,s,v in (('.6700',0,'-.00614875'),('.9700',1,'-.00612125')):
    assert F('.1543425')+(F(C)-s*F('.299890')-F('1.311965'))/4==F(v)
assert 7*F('.300185')-2*F('1.311965')-3*F('.147155')+F('.0720')==F('-.892100')
print(bijections,phases,units,radial,mods)
