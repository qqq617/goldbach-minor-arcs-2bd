#!/usr/bin/env python3
"""Finite lift/reduction and rational-corner test for the shared-short native J cut."""
from fractions import Fraction as F
from itertools import product
from math import gcd

records = nonzero = zero = nonprimitive = tail_units = 0
for c,P1,x in ((17*19,23,11),(29*31,13,7),(23*29,17,15)):
    X=x*pow(P1,-1,c)%c
    for p0,j0 in ((5,1),(5,2),(7,3),(11,4),(13,3)):
        b=p0*j0
        if gcd(P1,c*b)!=1:
            continue
        lanes=[v for v in range(9,27) if gcd(v,c*b)==1]
        for v,w,a,a1 in product(lanes,lanes,range(-12,13),range(-12,13)):
            if not a*a1 or a%p0==0 or a1%p0==0:
                continue
            L=P1*v
            R=P1*w
            gamma=a*pow(L,-1,b)%b
            gamma1=a1*pow(R,-1,b)%b
            assert gamma%p0!=0 and gamma1%p0!=0
            if gamma!=gamma1:
                assert (a*w-a1*v)%b!=0
                continue
            tail_units+=gcd(gamma,b)>1
            M=c*b
            A=a*pow(L,-1,M)-a1*pow(R,-1,M)
            assert A%b==0
            assert F(A*c,M).denominator==1 # all b lift terms have identical phase
            al,be=gcd(a,v),gcd(a1,w)
            v1,w1=v//al,w//be
            R1=gcd(v1,w1)
            s1,t1=v1//R1,w1//R1
            diff=(a//al)*t1-(a1//be)*s1
            records+=1
            if not diff:
                assert F(A*x,M).denominator==1
                zero+=1
                continue
            assert diff%b==0
            d0=gcd(R1,diff//b)
            Q=(R1//d0)*s1*t1
            k=diff//(b*d0)
            assert gcd(k,Q)==1
            assert gcd(c,v*w)==gcd(c,al*be*d0*Q)==1
            want=F(k*X*pow(Q,-1,c),c)
            assert (F(A*x,M)-want).denominator==1
            nonzero+=1
            nonprimitive+=al*be*d0>1
assert records==nonzero+zero and min(nonzero,zero,nonprimitive,tail_units)>0


# Independently test the same-long chart. Q keeps the common small factor once.
long_phase = crt_counts = nontiny_x = aliases = 0
for c,s,b,p0,x in ((101*103,47,15,5,11),
                   (107*109,53,21,7,13),
                   (113*127,59,44,11,23)):
    X=x*pow(s,-1,c)%c
    M=c*b
    for e1,e2 in product(range(4,25),repeat=2):
        if gcd(e1*e2*s,M)!=1:
            continue
        g0=gcd(e1,e2)
        q1,q2=e1//g0,e2//g0
        Q=g0*q1*q2
        for k in range(-12,13):
            a0=b*k*pow(q2,-1,q1)%q1
            ar=[a for a in range(q1*p0) if a%q1==a0 and a%p0==0]
            assert len(ar)==1
            crt_counts+=1
            for a in range(a0-q1*3,a0+q1*4,q1):
                a1=(q2*a-b*k)//q1
                assert (q2*a-b*k)%q1==0 and (a%p0==0)==(a1%p0==0)
                if a%p0==0:
                    continue
                z=a*pow(s*e1,-1,M)-a1*pow(s*e2,-1,M)
                assert z%b==0 and (F(z*x,M)-F(k*X*pow(Q,-1,c),c)).denominator==1
                long_phase+=1
        H=5000
        for y in range(-(c*g0//H),c*g0//H+1):
            if gcd(y*Q,c)!=1:
                continue
            target=Q*y%c
            centered=(target+c//2)%c-c//2
            assert 0<abs(Q*y)<c/2 and centered==Q*y and centered%Q==0
            aliases+=1
            nontiny_x+=y<0
assert min(long_phase,crt_counts,nontiny_x,aliases)>0
print("same long phases:",long_phase,"CRT progression checks:",crt_counts,
      "small integer lifts:",aliases)

maxima=[F(-9)]*6
corners=0
for n,r,ell,lam,tail,q in product(*[tuple(map(F,s.split())) for s in (
    ".25995 .26005", ".29989 .300185", ".199815 .20006",
    ".06245 .0625", "0 .00262", ".5624 .5625")]):
    sigma=r+lam
    h=n+sigma+q-1
    V=r+tail
    C0=n+r
    z=(h-sigma+r/2,lam+h-sigma,lam+h-V,3*V+h-lam-2*C0,2*h-lam-sigma,2*lam-h)
    assert z==(n+q-1+r/2,n+q+lam-1,n+q+2*lam-1-tail,2*r+3*tail+q-1-n,2*n+2*q+r-2,lam-n-r-q+1)
    maxima=list(map(max,maxima,z))
    corners+=1
assert maxima==list(map(F,("-.0273575","-.11495","-.05245","-.08922","-.054715","-.05974")))
print("lift records:",records,"nonzero:",nonzero,"zero:",zero,
      "nonprimitive:",nonprimitive,"gamma nonunit at tail only:",tail_units)
print("corners:",corners,"relative/shape exponents:",*[str(x) for x in maxima])
