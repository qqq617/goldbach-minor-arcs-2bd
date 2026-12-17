#!/usr/bin/env python3
"""Exact double-opposite marker changes and frame (no analytic assertions)."""
from fractions import Fraction as F
from math import gcd
from itertools import product

markers = changed = small = 0
for c,b,p0,j0,P1,P2 in ((101*103,35,7,5,13,17),
                       (107*109,52,13,4,17,19),
                       (113*127,55,11,5,17,19)):
    E=P1*P2
    for v0,w0,z in product((23,29,31),(37,41,43),(-5,-1,1,3)):
        # Choose a common residue for both transformed Fourier indices.
        z1=w0*z
        z2=v0*z
        v=P1*v0
        w=P2*w0
        y1=P2*z1
        y2=P1*z2
        if gcd(v*w*E*z,b*c)!=1:
            continue
        x0=v*y1%c
        assert x0==w*y2%c and x0
        assert E*v0*z1%c==E*w0*z2%c==x0
        for gamma in range(b):
            if gamma%p0==0:
                continue
            assert (F(-gamma*v*y1*pow(c,-1,b),b)
                    -F(-gamma*E*v0*z1*pow(c,-1,b),b)).denominator==1
            assert (F(-gamma*w*y2*pow(c,-1,b),b)
                    -F(-gamma*E*w0*z2*pow(c,-1,b),b)).denominator==1
            assert ((gamma*E*v0)%b)%p0 and ((gamma*E*w0)%b)%p0
            markers+=1
    for v0,w0,a1,a2 in product((23,29,31),(37,41,43),range(-12,13),range(-13,14)):
        if not a1*a2 or a1%p0==0 or a2%p0==0 or gcd(v0*w0*E,b*c)!=1:
            continue
        k=a1*w0-a2*v0
        if k%b:
            continue
        M=c*b
        x0=23
        L=(a1*pow(E*v0,-1,M)-a2*pow(E*w0,-1,M))
        new=F((k//b)*x0*pow(E*v0*w0,-1,c),c)
        assert (F(L*x0,M)-new).denominator==1
        changed+=1
    for L,s,j,y in product((j0,b),(47,53,59),(1,2,3),(-2,-1,1,2)):
        if gcd(b*s*E*L*j*y,c)!=1 or abs(E*j*y)>=c/2:
            continue
        x0=(b*s*E*j*y*pow(L,-1,c))%c
        X=x0*pow(b*s*E,-1,c)%c
        center=lambda x:(x+c//2)%c-c//2
        assert center(L*X)==j*y
        assert center(L*x0*pow(b*s,-1,c))==E*center(L*X)!=0
        assert center(L*x0*pow(b*s,-1,c))%E==0
        small+=1
assert min(markers,changed,small)>0

exps=[F(-9)]*8
corners=0
for n,r,l,a1,a2,q in product(*[tuple(map(F,s.split())) for s in (
    ".25995 .26005",".29989 .300185",".06245 .0625",
    "0 .00262","0 .00262",".5624 .5625")]):
    sig=r+l
    h=n+sig+q-1
    C0=n+r
    p1,p2=l-a1,l-a2
    base=h-sig+r/2
    shape=3*sig+h-l-p1-p2-2*C0
    collision=l+h+p1+p2-sig
    d1=3*(sig-p1)+h+p2-2*C0
    d2=3*(sig-p2)+h+p1-2*C0
    principal=base+2*F(".00262")+(max(d1,0)+max(d2,0))/4
    assert d1==2*r+2*l+q-1-n+3*a1-a2
    assert d2==2*r+2*l+q-1-n+3*a2-a1
    vals=(base+(max(0,shape)+max(0,collision))/2,shape,collision,
          principal,max(d1,d2),l+h-sig,2*h-l-sig,h+p1+p2-sig)
    exps=list(map(max,exps,vals))
    corners+=1
assert exps==list(map(F,("-.0223325","-.02934",".01005","-.0055875",
                        ".03578","-.11495","-.054715","-.05245")))
print("iterated-marker phase identities:",markers,"reduced phases:",changed,
      "centered product equalities:",small)
print("corners:",corners,"relative/shape exponents:",*[str(x) for x in exps])
