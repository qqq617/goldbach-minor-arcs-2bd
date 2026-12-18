#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

rng=Random(1410)
crt=diag=shared=same=nonunit=shifts=0
for pool in ((5,7,11,13),(7,11,13,17)):
    p1,p2,p3,p4=pool
    A=216
    q=p1*p2
    for typ,qp in ((0,p3*p4),(1,p2*p3),(2,q)):
        for h,hp in product(range(-p1+1,p1),repeat=2):
            if not h or not hp or gcd(h,q)>1 or gcd(hp,qp)>1:continue
            for z,sg in product((-81,-79,-59,-53,-31,29,31,53,79,81),(-1,1)):
                if gcd(z,q*qp)>1:continue
                mod=abs(z)
                ka=h*pow(q,-1,mod)%mod
                kb=hp*pow(qp,-1,mod)%mod
                det=h*qp-hp*q
                assert (ka==kb)==(det%mod==0)
                for k0 in (1,mod-1,rng.randrange(1,mod)):
                    if gcd(k0,mod)>1:continue
                    L0=A*pow(k0,-1,mod)%mod
                    lhs=F(sg*h*L0*pow(z,-1,q),q)-F(sg*hp*L0*pow(z,-1,qp),qp)
                    rhs=F(sg*(kb-ka)*L0,z)+F(sg*L0,z)*(F(h,q)-F(hp,qp))
                    assert (lhs-rhs).denominator==1
                    crt+=1
                    if ka==kb:
                        diag+=1
                        nonunit+=gcd(A,z)>1
                        if typ==2:
                            assert h==hp
                            same+=1
                        else:
                            assert det!=0
                            shared+=typ==1
    for z in (-53,59,79,53*59):
        for d,m,k0,v,vp in product((1,53,59),range(1,p1),range(3),range(-3,4),range(-3,4)):
            if z%d or gcd(d,p1*p2*p3*p4)>1:continue
            for p in (p2,p3,p4):
                a=(-z*(v if p==p3 else vp)*pow(d,-1,p))%p
                b=(a-p1*m)%p
                assert a!=b
            a=(-z*v*pow(d,-1,p1))%p1
            assert ((k0-a)%p1==0)==((k0+p1*m-a)%p1==0)
            shifts+=1
assert min(crt,diag,shared,same,shifts,nonunit)>0

corn=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y; B=p+e0-D; f=N-B; H=2*D-(1-N-B); J=2*D-H
    a=F('.018'); base=2*a+2*H-B
    assert B-F('.035')>D and B-D<D and H<D
    corn.append((base+3*D/4-B/2,base+D/2-B/2,base-D/2,base-F('.035'),
                 base-J,base-D,2*a+H-2*D))
out=list(map(max,zip(*corn)))
assert out==list(map(F,('-.012295','-.062310','-.081150','-.016120',
                        '-.208580','-.181180','-.191215')))
print(f"{crt} signed reciprocity grids, {diag} literal diagonals, {shared} one-prime overlaps, {same} same-q rows, {nonunit} A-nonunit-z")
print(f"{shifts} exact shifted-pole rows; {len(corn)} corners and worst {float(max(out)):+.6f}")
