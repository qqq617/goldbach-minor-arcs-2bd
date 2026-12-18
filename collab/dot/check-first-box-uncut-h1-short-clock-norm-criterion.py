#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

finite=zero=shared_z=0
for A,p,z in product((12,18,126),(5,11,13),(-22,-13,-9,7,11,18,26)):
    if gcd(A,p)>1:continue
    for k0 in range(abs(z)):
        if gcd(k0,z)>1:continue
        L0=A*pow(k0,-1,abs(z))%abs(z)
        for sg,v,w in product((-1,1),range(-3,4),range(-3,4)):
            if not 0<abs(v-w)<p:continue
            Kv,Kw=k0+z*v,k0+z*w
            if not (Kv%p and Kw%p):continue
            def W(j,v):
                value=(k0+z*v)*(L0+sg*z*j)-A
                assert value%z==0
                return sg*(value//z)
            assert all(Kv*W(j,w)-Kw*W(j,v)==sg*A*(w-v) for j in range(-4,5))
            mean=sum((int(W(j,v)%p==0)-F(1,p))*(int(W(j,w)%p==0)-F(1,p))
                     for j in range(p))/p
            assert mean==-F(1,p*p)
            finite+=1
            shared_z+=z%p==0
            for j in range(-6,7):
                if W(j,v)==0:
                    assert A%Kv==0
                    assert W(j,w)==sg*A*(w-v)//Kv and W(j,w)!=0
                    zero+=1
assert min(finite,zero,shared_z)>0

corn=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y; B=p+e0-D; FF=N-B
    H=2*D-(1-N-B); J=2*D-H; a=F('.018')
    assert FF<D<J
    corn.append((2*a-FF,2*a-2*D,D-B-FF-J,2*D-B-FF-2*J))
out=list(map(max,zip(*corn)))
assert all(x<0 for x in out)
print(f"{finite} exact distinct-clock same-prime means, {shared_z} with p|z, {zero} nonzero opposite clocks at one zero")
print(f"{len(corn)} corners, diag/same-p/zero/clock+time-zero: {[float(x) for x in out]}")
