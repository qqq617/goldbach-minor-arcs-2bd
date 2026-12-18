#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(a,m):return pow(a,-1,abs(m)) if abs(m)>1 else 0

centers=holes=roots=zero=0
for p,A,a,z,U,sg,y in product((5,7,11),(6,18),(1,2),(-17,13,18),
                               range(1,24),(-1,1),range(-40,41)):
    if gcd(A*a*z,p)>1 or gcd(U,z)>1 or (U*y+sg*A)%z:continue
    L=(U*y+sg*A)//z
    active=[]
    for g in range(1,p):
        Up=U+a*z*g
        real=(L+a*g*y)%p==0
        cyclic=Up%p!=0 and (y+sg*A*inv(Up,p))%p==0
        assert real==cyclic
        roots+=real
        active.append(int(real))
    assert sum(active)==int(gcd(L*y,p)==1)
    for g,t in enumerate(active,1):
        direct=F(t)-F(sum(active),p-1)
        center=F(int((L+a*g*y)%p==0))-F(int(gcd(L*y,p)==1),p-1)
        assert direct==center
        centers+=1
        holes+=gcd(L*y,p)>1
    T0=[int((U+a*z*g)%p!=0) for g in range(1,p)]
    for g,t in enumerate(T0,1):
        assert F(t)-F(sum(T0),p-1)==-int((U+a*z*g)%p==0)+F(int(U%p!=0),p-1)
        zero+=1
assert min(centers,holes,roots,zero)>0

readback=0
for A,U,z,sg,s in product((6,18,72),range(2,43),(-17,-13,11,19),(-1,1),range(-5,6)):
    if gcd(U,z)>1 or A%U==0:continue
    y=(-sg*A*inv(U,z))%abs(z)+2*z
    yp=z*s-y
    A1=(U*y+sg*A)//z
    A2=(U*yp-sg*A)//z
    assert A1 and A2 and A1+A2==U*s
    for d in (-4,-1,1,3):
        Up=U+z*d
        if Up==0 or A%Up==0:continue
        B1=A1+d*y
        B2=A2+d*yp
        assert B1 and B2 and B1+B2==Up*s
        assert U*B1-Up*A1==-sg*A*d
        assert A1*B2-A2*B1==sg*A*d*s
        readback+=1
assert readback

corn=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y; B=p+e0-D; FF=N-B; H=2*D-(1-N-B); J=2*D-H
    assert J+H==2*D
    corn.append((-D,-2*D,F('.0315')+H-B-D))
out=list(map(max,zip(*corn)))
assert all(x<0 for x in out)
print(f"{centers} exact shifted unit centers including {holes} omitted slopes, {roots} present roots and {zero} h=0 coefficients")
print(f"{readback} exact signed two-readback rows, {len(corn)} corners {[float(x) for x in out]}")
