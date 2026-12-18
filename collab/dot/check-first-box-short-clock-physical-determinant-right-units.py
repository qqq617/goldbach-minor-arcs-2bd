#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

rows=active=harm=zero=0
for A,U,z,d,y,sg in product((6,18,72),range(2,16),(11,13,-17),(-3,-1,1,2),range(-17,18),(-1,1)):
    Up=U+z*d
    if not Up or A%U==0 or A%Up==0 or gcd(U,z)>1 or (U*y+sg*A)%z:
        continue
    A1=(U*y+sg*A)//z
    B1=A1+d*y
    assert A1 and B1
    for s in range(-48,49):
        A2=U*s-A1
        B2=Up*s-B1
        assert A2 and B2 and A1*B2-A2*B1==sg*A*d*s
        if s==0:
            assert A2==-A1 and B2==-B1
            zero+=1
        for p in (5,7,11,13):
            if (A*d)%p==0: continue
            if s%p==0:
                assert (A2%p==0)==(A1%p==0)
                assert (B2%p==0)==(B1%p==0)
                active+=(A2%p==0 or B2%p==0)
                harm+=1
            else:
                assert (A1*B2-A2*B1)%p
        rows+=1
assert min(rows,active,harm,zero)>0

corn=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y
    B=p+e0-D
    H=2*D-(1-N-B)
    J=2*D-H
    assert J>D
    corn.append((-D,-J))
out=list(map(max,zip(*corn)))
print(f"{rows} exact determinant rows, {active} active prior recoveries in {harm} marked progressions, {zero} zero rows")
print(f"{len(corn)} corners, {[float(x) for x in out]}")
