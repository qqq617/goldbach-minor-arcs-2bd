#!/usr/bin/env python3
"""Exact indicator algebra, multiplicative mean, and group frame for own/opposite masks."""
from fractions import Fraction as F
from itertools import product
from math import gcd

for a,b,o1,o2,s,p in product((0,1),repeat=6):
    old=(1-s)*(1-p)*(1-a)*(1-b)
    new=old*(1-o1)*(1-o2)
    assert old-new==(1-s-p+s*p)*(1-a-b+a*b)*(o1+o2-o1*o2)
    assert (a+b-a*b)==int(bool(a or b))
    assert (o1+o2-o1*o2)==int(bool(o1 or o2))

# A p0-divisible y has the same phase in each unit-at-p0 tail fiber.
checks=0
for p0,j0,c,v in ((5,6,17*19,7),(7,4,23*29,11),(11,9,31*37,13)):
    b=p0*j0
    assert gcd(c*v,b)==1
    for tail,k in product(range(j0),(-7,-1,1,3)):
        y=p0*k
        rows=[z for z in range(b) if z%j0==tail and z%p0!=0]
        assert len(rows)==p0-1
        phases={(-z*v*y*pow(c,-1,b))%b for z in rows}
        assert len(phases)==1
        checks+=1

specs = {
    "full": lambda s,h,p,t:(s,h,0,0),
    "self_whole": lambda s,h,p,t:(s-p,h+p,p,2*p),
    "shared_original": lambda s,h,p,t:(s-p,h,0,p),
    "self_group": lambda s,h,p,t:(s-p,h+p,p,p),
    "opposite_group": lambda s,h,p,t:(s,h+p,p,p),
    "opposite_and_own_group": lambda s,h,p,t:(s-t,h+p+t,p+t,p+2*t),
    "double_pair_opposite": lambda s,h,p,t:(s-p,h+t,t,p+t),
    "double_pair_own_opposite": lambda s,h,p,t:(s-p,h+p+t,p+t,p+t),
}
peaks={name:F(-9) for name in specs}
maxima={}
for n,r,ell,lam,t1,t2,q in product(*[tuple(map(F,s.split())) for s in (
    ".25995 .26005",".29989 .300185",".199815 .20006",".06245 .0625",
    "0 .00262","0 .00262",".5624 .5625")]):
    p1,p2=lam-t1,lam-t2
    sig=r+lam
    h=n+sig+q-1
    C0=n+r
    def compute(name,p,t):
        V,H,M,G=specs[name](sig,h,p,t)
        shape=3*V+H-lam-2*C0
        collision=lam+H-V
        z=V+H-2*sig-2*M+G
        return max(z+lam,z+r/2+(max(F(0),shape)+max(F(0),collision))/2)
    if not maxima:
        maxima={**{k:F(-9) for k in (
        "full_single_own","directed_first_own","directed_second_own",
        "directed_both_own","double_first_own","double_both_own")},
        "max_short_aperture":F(-9),"max_ratio_big_digits":F(-9)}
    vals={k:compute(k,p1,p2) for k in specs}
    for k in specs:
        peaks[k]=max(peaks[k],vals[k])
    W=vals["full"]
    D=vals["self_whole"]
    S=vals["shared_original"]
    U=vals["self_group"]
    A=vals["opposite_group"]
    B=vals["opposite_and_own_group"]
    E=vals["double_pair_own_opposite"]
    F2=compute("double_pair_opposite",p2,p1)
    E2=compute("double_pair_own_opposite",p2,p1)
    outputs=dict(full_single_own=(W+D)/2,directed_first_own=(U+A)/2,
        directed_second_own=(S+B)/2,directed_both_own=(U+B)/2,
        double_first_own=(E+F2)/2,double_both_own=(E+E2)/2,
        max_short_aperture=h+p1+2*p2-lam-sig,max_ratio_big_digits=h+p1+2*p2-sig)
    for k in outputs:
        maxima[k]=max(maxima[k],outputs[k])

assert checks>0
assert list(peaks.values())==list(map(F,(
    ".0178025","-.0223325","-.0273575","-.0848325",
    ".0490525",".0228275","-.0223325","-.0370525")))
assert list(maxima.values())==list(map(F,(
    "-.002265","-.01789","-.002265","-.0310025",
    "-.0303475","-.0396725","-.05245",".01005")))
print("indicator records:",64,"p0-constant Fourier records:",checks)
print("group maxima:", {k:str(x) for k,x in peaks.items()})
print("mixed maxima:", {k:str(x) for k,x in maxima.items()})
