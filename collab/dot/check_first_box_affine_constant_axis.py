"""Finite geometry and exact corner arithmetic for the affine Gauss constant."""
from fractions import Fraction as F
from itertools import product
from math import gcd

gcd_checks=0
for u,b,xi,v in product((11,13,17,19),range(-12,13),range(-24,25),range(-4,5)):
    if b==0 or xi%u==0:
        continue
    c=u*b
    rho=gcd(c,xi)
    assert b%rho==0 and abs(b)>=rho
    assert (xi-c*v)!=0 and (xi-c*v)%u
    assert gcd(c//rho,xi//rho)==1
    gcd_checks+=1

worst,worst_shape=F(-1),F(-1)
for z,s,q in product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),
                     (F(".5624"),F(".5625"))):
    f,h,v=z+s-q,z+s+q-1,1-z-q
    p=z-f
    K=h+2*s
    for gm,M in product((F(".2895"),F(".29010")),(F(0),F(".032"))):
        B=s+gm+M
        rectangle=2*(z+B)+v
        assert B+4*s<rectangle and B+2*s<rectangle
        worst_shape=max(worst_shape,B+4*s-rectangle)
        target=2*z+4*s+2*v
        raw=(gm-z-4*s)-F(3,2)*M+(K+3*s-2*gm)+(z-gm)+(p-z)+2*(z+B)+3*v+F(".005")
        assert raw-target == -f+M/2+F(".005")
        worst=max(worst,raw-target)
assert worst == F("-.00634")
assert worst_shape <= F("-.116295")
print(f"{gcd_checks} exact gcd/nonzero checks; worst normalized exponent {float(worst)}")
print(f"Worst fourth-volume tail margin {float(worst_shape)}")
