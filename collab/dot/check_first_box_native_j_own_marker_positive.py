#!/usr/bin/env python3
"""Exact own-marker phase and positive whole-square frame audit."""
from fractions import Fraction as F
from itertools import product
from math import gcd

records=phase=0
for c,b,p0,P in ((101*103,35,7,13),(107*109,52,13,17),(113*127,55,11,19)):
    H=8000
    for v0,z in product((23,29,31,37),(-7,-2,1,5)):
        v=P*v0
        y=P*z
        vp=P*v
        if gcd(vp*z,c*b)!=1:
            continue
        x0=v*y%c
        assert x0 and vp*z%c==x0
        for gamma in range(b):
            if gamma%p0==0:
                continue
            assert ((gamma*vp)%b)%p0!=0
            assert F(-H*y,b*c)==F(-H*P*z,b*c)
            assert F(H,b)==F(H*P,b*P)
            assert (F(-gamma*v*y*pow(c,-1,b),b)
                    -F(-gamma*vp*z*pow(c,-1,b),b)).denominator==1
            records+=1
    for v,w,a,a1 in product((23,29,31),(37,41,43),range(-16,17),range(-18,19)):
        M=b*c
        if not a*a1 or a%p0==0 or a1%p0==0 or gcd(v*w*P,M)!=1:
            continue
        f=a*w-a1*v
        if f%b:
            continue
        x0=17
        A=a*pow(P*P*v,-1,M)-a1*pow(P*P*w,-1,M)
        assert A%b==0
        want=F((f//b)*x0*pow(P*P*v*w,-1,c),c)
        assert (F(A*x0,M)-want).denominator==1
        phase+=1
assert records and phase

maxima=[F(-9)]*8
corners=0
for n,r,ell,lam,tail,q in product(*[tuple(map(F,s.split())) for s in (
    ".25995 .26005",".29989 .300185",".199815 .20006",
    ".06245 .0625","0 .00262",".5624 .5625")]):
    sig=r+lam
    h=n+sig+q-1
    C0=n+r
    p=lam-tail
    L=h-sig+r/2
    dz=lam+h-sig
    shape=3*sig+h-2*p-lam-2*C0
    col=lam+h+2*p-sig
    self=max(dz,L+(max(0,shape)+max(0,col))/2)
    full=max(dz,L+max(0,3*sig+h-lam-2*C0)/2)
    assert full==3*h/2-n
    cross=(self+full)/2
    vals=(shape,col,self,full,cross,dz,self-p,h+2*p-sig)
    maxima=list(map(max,maxima,vals))
    corners+=1
assert maxima==list(map(F,("-.02934",".01005","-.0223325",".0178025",
      "-.002265","-.11495","-.0848325","-.05245")))
print("own-marker phase records:",records,"reduced lifts:",phase)
print("corners:",corners,"exact exponents:",*[str(x) for x in maxima])
