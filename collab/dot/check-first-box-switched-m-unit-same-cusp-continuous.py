#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product

# Coordinates use the second primitive lift divided by sqrt(b).
# Its Gram is exactly [[b+1, tau_1], [tau_1, (b+1)/b]].
def local(b, lam, a, c):
    D, E, B = F(b+1), F(b+1,b), lam
    det = D*E-B*B
    assert det > 0
    l1,l2 = a
    r1,r2 = c
    return (E*l1*r1-B*(l1*r2+l2*r1)+D*l2*r2)/det

rows=extra=0
for b, u in product((2,3,5,7,11,19,101),range(-8,9)):
    lam=F(u,4)
    alpha2=F(b)*lam**2/(b+1)**2
    assert alpha2 <= F(8,9)
    rr=local(b,lam,(1,0),(1,0))
    sr=local(b,lam,(lam,1),(1,0))
    assert rr==F(1,b+1)/(1-alpha2)
    assert sr==lam/F((b+1)**2)/(1-alpha2)
    # (10.6) plus/minus pairing; agreement with the inverse Gram for all valuations.
    vals=[F(1),lam]
    for v in range(2,7):
        vals.append(lam*vals[-1]-vals[-2])
    for v,w in product(range(7),repeat=2):
        a,c=(vals[v], vals[v-1] if v else F(0)),(vals[w], vals[w-1] if w else F(0))
        p0=a[0]*c[0]+b*a[1]*c[1]
        p1=a[0]*c[1]+a[1]*c[0]  # coefficient of sqrt(b) in plus pairing
        spectral=(p0-F(b,b+1)*lam*p1)/((b+1)*(1-alpha2))
        assert local(b,lam,a,c)==spectral
        assert abs(spectral)<=9*(v+1)*(w+1)
        extra+=1
    rows+=1

theta=F(7,64)
base,plateau=[],[]
for X,Y,d,p,e in product(*[tuple(map(F,r)) for r in [
    ('0.14995','0.15005'),('0.25995','0.26005'),('0.199815','0.20006'),
    ('0.49995','0.50000'),('0.06245','0.06250')]]):
    N=X+Y
    B=p+e-d
    J=1-N-B
    H=2*d-J
    f=N-B
    base.append(f+2*H-N-2*d)
    plateau.append(theta*(H+2*d)-H)
assert max(base)==F('-.417240')
assert max(plateau)==F('-.109580390625')
print(f"{rows} S and R rows, {extra} auxiliary rows, {len(base)} corners")
print(f"continuous: {float(max(base)):.12f}; small Y: {float(max(plateau)):.12f}")
