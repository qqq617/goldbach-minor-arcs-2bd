#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

def mob(n):
    x=n
    sign=1
    p=2
    while p*p<=x:
        if x%p==0:
            x//=p
            if x%p==0:return 0
            sign=-sign
        p+=1
    return -sign if x>1 else sign

def inv(x,n):
    return pow(x,-1,n) if n>1 else 0

rng=Random(12181412)
rows=unit=mixed=one=same=0
for q,qp in ((35,143),(35,55),(35,35)):
    for z in (-243,-169,-129,-93,-43,29,43,93,121,169,243,387):
        if gcd(z,q*qp)>1:continue
        n=abs(z)
        for A,h,hp,sig in product((12,24,648,216),(-4,-3,-2,1,3,4),(-4,-3,1,2,3,4),(-1,1)):
            if not h or not hp or gcd(h,q)>1 or gcd(hp,qp)>1:continue
            ka=h*inv(q,n)%n
            kb=hp*inv(qp,n)%n
            if ka==kb:continue
            Delta=h*qp-hp*q
            assert Delta
            m=gcd(n,A*Delta)
            assert A*Delta%m==0
            Z=n//m
            coeff=(sig*A*(kb-ka)//m)*(1 if z>0 else -1)
            assert gcd(coeff,Z)==1
            ds=[d for d in range(1,n+1) if n%d==0 and gcd(d,Z)==1 and mob(d)]
            for k0 in (0,1,n-1,rng.randrange(n),rng.randrange(n)):
                dd=sum(mob(d) for d in ds if k0%d==0)
                assert (int(gcd(k0,Z)==1)*dd)==int(gcd(k0,n)==1)
                if gcd(k0,n)==1:
                    L0=A*inv(k0,n)%n
                    phase=F(sig*(kb-ka)*L0,z)-F(coeff*inv(k0,Z),Z)
                    assert phase.denominator==1
                    unit+=1
                else:
                    mixed+=gcd(k0,Z)==1
                rows+=1
                one+=Z==1
                same+=q==qp
assert min(rows,unit,mixed,one,same)>0

corn=[]
Z=F('.0075')
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y
    B=p+e0-D
    H=2*D-(1-N-B)
    J=2*D-H
    a=F('.018')
    base=2*a+2*H-B
    corn.append((base+3*D/4-B/2+3*Z/2,base+D/2-B/2+Z,
                 base-D/2+Z,base-F('.035')+Z,base-J+Z,base-D+Z,base-2*D+Z))
out=list(map(max,zip(*corn)))
assert out[:6]==list(map(F,('-.001045','-.054810','-.073650','-.008620','-.201080','-.173680')))
assert out[6]<0
print(f"{rows} unequal-κ conductor and unit checks; {unit} exact signed reduced phases; {mixed} complement-prime holes")
print(f"{one} trivial residual periods, {same} same-q unequal rows. {len(corn)} exact corners, worst {float(max(out)):+.6f}")
