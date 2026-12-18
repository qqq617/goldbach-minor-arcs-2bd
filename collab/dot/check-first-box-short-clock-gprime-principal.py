#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

def inv(x,n):
    return pow(x,-1,abs(n)) if abs(n)>1 else 0

local=unit_zero=0
for p in (5,7,11,13,17):
    for U,a,z,C in product(range(p),range(1,4),range(1,4),range(1,p)):
        if gcd(a*z*C,p)>1:continue
        left=[0]*p
        for g in range(1,p):
            x=(U+a*z*g)%p
            if x:left[C*inv(x,p)%p]+=1
        right=[int(j!=0) for j in range(p)]
        if U:right[C*inv(U,p)%p]-=1
        assert left==right
        local+=1
        unit_zero+=U==0

rng=Random(141430)
ct=et=shift=0
for p1,p2,p3,p4 in ((5,7,11,13),(7,11,13,17)):
    A=216
    q,qp=p1*p2,p3*p4
    for z,sg,h,hp in product((-81,-53,-27,29,53,81),(-1,1),range(-3,4),range(-3,4)):
        if gcd(z,q*qp)>1 or gcd(h,q)>1 or gcd(hp,qp)>1:continue
        for U in (1,-1,rng.randrange(3,120),rng.randrange(-120,-3)):
            if A%U==0 or gcd(U,z*p1*p2)>1:continue
            L0=A*inv(U,z)%abs(z)
            lhsz=F(-sg*h*L0*inv(q,z),z)
            lhsp1=F(-sg*A*h*inv(p2*z*U,p1),p1)
            C=F(-sg*A*h*inv(p2*U,z*p1),z*p1)
            assert (lhsz+lhsp1-C).denominator==1
            for y in (-(sg*A*inv(p2*U,z*p1))%abs(z*p1),):
                assert (U*p2*y+sg*A)%(z*p1)==0 and U*p2*y+sg*A
                ct+=1
            lhsp2=F(-sg*A*h*inv(p1*z*U,p2),p2)
            E=F(-sg*A*h*inv(U,z*q),z*q)
            assert (lhsz+lhsp1+lhsp2-E).denominator==1
            y=(-sg*A*inv(U,z*q))%abs(z*q)
            assert (U*y+sg*A)%(z*q)==0 and U*y+sg*A
            et+=1
            for M,Ux in ((z*p1,p2*U),(z*q,U)):
                alpha=F(-sg*A*inv(Ux,M),M)+F(sg*L0,q*z)
                ll=round(alpha)
                yy=-sg*A*inv(Ux,M)-ll*M
                assert abs(yy)<=abs(M)*(abs(alpha-ll)+F(1,q))
                assert (Ux*yy+sg*A)%M==0
                shift+=1
assert min(local,unit_zero,ct,et,shift)>0

corn=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y; B=p+e0-D; H=2*D-(1-N-B)
    a=F('.018'); Z=F('.0315')
    corn.append((H-D,2*H-2*D,2*H-B-D,2*H-B-D+Z,2*a+H-D))
out=list(map(max,zip(*corn)))
assert out==list(map(F,('-.0274','-.0548','-.21718','-.18568','.0086')))
print(f"{local} exact local principal coefficient grids including {unit_zero} unshifted holes")
print(f"{ct} constant carriers, {et} shifted-to-unshifted carriers, {shift} signed real-shift occupancy identities")
print(f"{len(corn)} corners: new single/full/projected tails and old single {[float(x) for x in out]}")
