#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product

theta,c,alpha=F(7,64),F('.0008'),F('.018')
near,first,second,width=[],[],[],[]
rows=0
for U,V,D,p,e in product(*[tuple(map(F,r)) for r in [
    ('0.14995','0.15005'),('0.25995','0.26005'),('0.199815','0.20006'),
    ('0.49995','0.50000'),('0.06245','0.06250')]]):
    N=U+V
    B=p+e-D
    J=1-N-B
    H=2*D-J
    f=N-B
    K0,Y0=f+2*D,H+2*D
    near.append(2*D-N+alpha/2+c/2+f/2-F(3,20)*H)
    first.append((1-2*theta)*c+(-F(1,2)+2*theta)*f-theta*alpha)
    second.append(theta*Y0-H/2)
    width.append(2*D-F(33,20)*H)
    # Breakpoints and an interior sampling of the two aperture exponents.
    Gmax=f-alpha
    for G in (F(0),Gmax/2,Gmax):
        for xi in [F(i,1000) for i in range(450)]+[f-c,K0]:
            if xi<0 or xi>K0:
                continue
            v1=(-xi+G-c)/2
            v2=max(-xi,c-f)/2
            cost=theta*xi+min(v1,v2)+max(F(0),(f-xi)/2)
            assert cost<=f/2
            rows+=1
    for z in [F(i,1000) for i in range(575)]+[H,Y0]:
        if z<0 or z>Y0:
            continue
        norm=-min(z,H)/2+max(F(0),(H-z)/2)+theta*z
        assert norm<=H/2
        rows+=1

assert max(near)==F('-.002454')
assert max(first)==F('-.01462296875')
assert max(second)==F('-.023522890625')
assert min(width)==F('.11514525')
print(f"{len(near)} exact corners and {rows} aperture cases")
for name,data,lookup in [('near',near,max),('tiny x',first,max),
                         ('tiny y',second,max),('minimum width',width,min)]:
    print(f"{name}: {float(lookup(data)):.12f}")
