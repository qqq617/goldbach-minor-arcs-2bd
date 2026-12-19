"""Finite exact CRT phase/unit/recovery and independent containing powers."""
from fractions import Fraction as F
from itertools import product
from math import gcd

cases=recovery=0
for (u,d), pp, VV, p, V, g, A in product(
    ((17,13),(19,17),(23,13)),(5,7),(29,31),(3,11),(37,41),
    (-3,-2,1,2),(1,43,47)
):
    c=u*pp*VV
    s=p*V
    c0=u*VV
    if gcd(A*g*d*s,c)>1:
        continue
    x=A*g*pow(d,-1,c)%c
    x0=A*g*pow(d*pp,-1,c0)%c0
    assert (pp*x0-x)%c0==0
    assert (pp*x0*pow(A,-1,c0)-g*pow(d,-1,c0))%c0==0
    recovery+=1
    for h in (-11,-3,-1,1,2,5,7,11):
        if gcd(h,c*s)>1:
            continue
        y=h*x*pow(s,-1,c)%c
        z=sum((y*pow(c//r,-1,r)%r)*(c//r) for r in (u,pp,VV))
        assert (z-y)%c==0
        local=y*pow(c0,-1,pp)%pp
        # Every nonzero additive phase occurs once on the local unit sum;
        # in the cyclotomic basis its full unit sum is therefore -1.
        assert sorted(local*v%pp for v in range(1,pp))==list(range(1,pp))
        assert (y*pow(pp,-1,c0)-h*x0*pow(s,-1,c0))%c0==0
        cases+=1
assert (cases,recovery)==(3168,576)

N=F(".25995")
J=F(".05983")
Rlo=F(".29989")
Rhi=F(".300185")
Slo=F(".35972")
Shi=F(".362685")
H=F(".185235")
assert Rhi/4+H/2-J-Slo/2==F("-.07202625")
assert Shi/4+3*H/4-N/2-Rlo/4-J==F("-.03518000")
assert H-N==F("-.074715")
assert H-Rlo==F("-.114655")
print(cases,"unit phase and principal cases;",recovery,"residue readbacks; four containing exponents")
