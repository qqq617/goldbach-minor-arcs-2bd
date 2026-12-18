#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

def mobius(n):
    mu=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p; mu=-mu
            if n%p==0:return 0
        p+=1
    return -mu if n>1 else mu

prim=joins=zero_u=zero_v=0
for A,b,s,d,sg,u,v in product((6,18),(-17,13,23),(-3,2),(-2,1,4),(-1,1),range(-15,16),range(1,17)):
    if (sg*A-u*v)%b:continue
    z=(sg*A-u*v)//b
    U=v-d*z
    n=b+d*u
    m=-b+s*v
    y=-u
    yp=s*z-y
    assert (U*y+sg*A)==z*n
    assert (v*y+sg*A)==z*b
    assert (v*yp-sg*A)==z*m
    assert (n*m-sg*A*d*s)%b==0
    assert (n*m-sg*A*d*s)//b==U*s-n
    assert b*U==v*(b+d*u)-d*sg*A
    joins+=1
    recovered=[]
    for f in range(1,gcd(v,z)+1):
        if gcd(v,z)%f:continue
        assert A%f==0
        assert u*(v//f)+b*(z//f)==sg*(A//f)
        recovered.append(mobius(f))
    assert sum(recovered)==int(gcd(U,z)==1)
    prim+=1
    if n==0 or m==0:
        assert n*m-sg*A*d*s!=0

for p1,p3,p4 in ((3,5,7),(5,7,11)):
    Pu,Pv=p1*p3,p4*p3
    for a,b,s,d,f,sg in product((1,2),(1,2),(1,2),(1,2),(1,2),(-1,1)):
        if gcd(d,p1)>1 or gcd(s*f,p4)>1 or gcd(b,p1*p3*p4)>1:continue
        for v in range(Pv):
            # Sum the u factor retaining the actual bilinear p3 edge.
            vals=[(int((b+d*u)%p1==0)-F(1,p1))*
                  (int(((b+d*u)*(-b+s*f*v)-sg*a*d*s)%p3==0)-F(1,p3))
                  for u in range(Pu)]
            assert sum(vals)==0
            zero_u+=1
        for u in range(Pu):
            vals=[(int((-b+s*f*v)%p4==0)-F(1,p4))*
                  (int(((b+d*u)*(-b+s*f*v)-sg*a*d*s)%p3==0)-F(1,p3))
                  for v in range(Pv)]
            assert sum(vals)==0
            zero_v+=1
assert min(prim,joins,zero_u,zero_v)>0

corn=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y; B=p+e0-D; J=1-N-B
    corn.append((N-F('.005')-2*D,B+J-2*D,
                 D-N+F('.001'),2*D-B-J+F('.001'),D-B-F('.001')))
assert min(i[0] for i in corn)==F('.004780')
assert max(i[2] for i in corn)<0 and max(i[3] for i in corn)<0
print(f"{joins} exact pivot and primitive f rows; {zero_u}, {zero_v} vanishing complete coordinate means with p₃ edge")
print(f"{len(corn)} corners, min width gaps {[float(min(col)) for col in list(zip(*corn))[:2]]}; max fake row ratios {[float(max(col)) for col in list(zip(*corn))[2:4]]}")
