#!/usr/bin/env python3
from fractions import Fraction
from itertools import product
from math import gcd, isqrt

C=(146161,147033,147325,499179,60769,147650)
vals=[-10**12]*4
for sh in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(x+y for x,y in zip(C,sh))
    nu,q=a+b+c,pi+eta
    f,h=nu-q+s,nu+q+s-10**6
    r=2*s-h
    for g,d,z in product((28000,f),(0,f),(0,110000)):
        if d>g: continue
        E=128*(h+2*s-nu)-64*g+14*(f-g)+192*d-50*z
        EH=128*(h+2*s-nu-z)-64*f+192*d
        now=(4*f-2*h+r,-2*h+r,E-32*(d+r),EH-32*(d+r))
        vals=list(map(max,zip(vals,now)))
assert vals==[-36067,-148971,-1624896,-1624896],vals

congruence=zero=0
for r,s in ((11,13),(13,19),(17,29),(23,31)):
    p=r*s
    horns=tuple(x for x in range(-5,6) if x)
    assert max(horns)-min(horns)<min(r,s)
    for w in range(1,75):
        if gcd(w,p)!=1: continue
        for h,hp,k in product(horns,horns,range(-17,18)):
            if h==hp: continue
            z=k*h*hp-w*(hp-h)
            good=(k-w*(pow(h,-1,p)-pow(hp,-1,p)))%p==0
            assert good==(z%p==0)
            congruence+=1
            if good:
                assert k
            if z==0:
                u=gcd(h,hp); H,H2=h//u,hp//u
                assert gcd(H*H2,H2-H)==1
                assert w%abs(H*H2)==0
                assert Fraction(w*(H2-H),u*H*H2)==k
                zero+=1
assert zero
print("carrier congruences and actual zero exceptions:",congruence,zero)
print("small-T/AP auxiliary exponents and two complete pole maxima:",vals)
