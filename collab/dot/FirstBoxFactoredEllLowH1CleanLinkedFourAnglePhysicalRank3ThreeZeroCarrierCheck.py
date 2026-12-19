"""Exact nonzero-carrier readback and corners for the all-three-aligned k=0 annex."""
from fractions import Fraction as F
from itertools import product
from math import gcd,prod,isqrt

p=(7,11,13)
P=prod(p)
q=5
ap_cases=0
lift_cases=0
for f,u,v in product((3,4,6,8,9,12,16,18),range(-5,6),range(-6,7)):
    if u==0 or v==0:
        continue
    c=P//p[2]
    target=-(P//p[0]*u+P//p[1]*v)*pow(c,-1,f)%f
    ap=[w for w in range(-8,9) if w and w%f==target]
    true=[w for w in range(-8,9) if w and ((P//p[0])*u+(P//p[1])*v+c*w)%f==0]
    assert ap==true
    ap_cases+=1
    for w in ap:
        R=(P//p[0])*u+(P//p[1])*v+c*w
        assert R and gcd(R,P)==1 and R%f==0
        a=abs(R//f)
        ds=set()
        for y in range(1,isqrt(a)+1):
            if a%y==0:
                ds.update((y,-y,a//y,-(a//y)))
        for xi in ds:
            if gcd(xi,q*P)!=1:
                continue
            a0=-q*(R//f)//xi
            assert a0 and a0%q==0 and f*xi*a0==-q*R
            lift_cases+=1
assert ap_cases==960 and lift_cases>0
# N_f^3 L^6/(f S^2) = XN_f^2L^7/S^3 after N_f=fS^3/E and EXL=S^4.
assert 3*3-2==2*3-3+4 and 6==7-1
hi=max(F(7,12)*F('.1700')+F(19,24)*s-F(11,12)*b-(2*z+s-q)/4
       for s,z,q,b in product((F('.299890'),F('.300185')),
                              (F('.289950'),F('.290050')),
                              (F('.562400'),F('.562500')),
                              (F('.289900'),F('.290300'))))
assert hi==-F(39959,4800000) and hi<F('-.0054')
print(ap_cases,lift_cases,hi)
