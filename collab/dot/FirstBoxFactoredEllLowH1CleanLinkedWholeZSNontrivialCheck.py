from itertools import product
from fractions import Fraction as F
from math import gcd

C={"active_ap":0,"carrier":0,"mean_arms":0,"empty_two_s":0}
p0,p1,p2,q=11,13,17,19
m=p0*p1*p2*q

for q0 in ((p1,p2),(p1,),(p2,),()):
    means=[p for p in (p0,p1,p2) if p not in q0]
    for s,d,az,t in product([q]+means,(5,7,8,9,23),(1,5,7,8,9,23),range(-14,15)):
        if not t or d%az or gcd(t,m)!=1:
             # A smaller true unit domain suffices for these finite checks.
            continue
        qp,sp=(1,1) if s==q else (q,s)
        for angles in product((-4,-2,-1,1,3,5),repeat=len(q0)):
            if len(set(angles))!=len(angles): continue
            for p,a in zip(q0,angles):
                z1=(-d*sp*t*a*pow(qp*az,-1,p))%p
                assert (qp*az*z1+d*sp*t*a)%p==0
                assert (q*az*z1+d*s*t*a)%p==0
                C["active_ap"]+=1
            if len(q0)==2:
                a1,a2=angles
                p,pb=q0
                z1=(-d*sp*t*a1*pow(qp*az,-1,p))%p
                for z in (z1-p,z1,z1+p):
                    assert (qp*az*z+d*sp*t*a1)%p==0
                    carrier=qp*az*z+d*sp*t*a2
                    assert carrier%p and carrier
                    C["carrier"]+=1
            C["mean_arms"]+=1

for ell,s in product(range(-140,141), (p0*q,p0*p1,p1*q,p2*q)):
    if ell:
        assert ell%s
        C["empty_two_s"]+=1

R=[]
ff=lambda *a:tuple(map(F,a))
for S,B,b,g,H in product(ff(".29989",".300185"),ff(".2899",".2903"),
                         ff("0",".0054"),ff("0",".00275"),ff("0",".0085")):
    K=S/2
    U=b+2*S-B
    Z=U-H
    n4=S-b-2*g-B+(S-K-H)/2
    R.append((n4-Z/2,n4-S/2))
assert tuple(map(max,zip(*R)))==ff("-.06990375","-.06476125")
print(C)
