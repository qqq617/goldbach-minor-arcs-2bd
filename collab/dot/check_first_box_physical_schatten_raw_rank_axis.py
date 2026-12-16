#!/usr/bin/env python3
"""Finite one-edge gate, axis identity, and exact exponent corners."""
from fractions import Fraction as Q
from itertools import product

u,p,q,p2,q2=13,17,19,23,29
D,D2=p*q,p2*q2
assert D*D2 % u

for s,t,h,v,d,e,eps in product(range(3),range(3),range(-2,3),range(-2,3),
                                   range(1,3),range(1,3),[1,u,p,q,p2,q2]):
    H=u*h-D*((t-s)*pow(D,-1,u)%u)
    assert H%u==(s-t)%u
    def z(num,inv,mod):
        return Q((num*pow(inv,-1,mod))%mod,mod)
    phase=(z(eps*v*H,u*D2*q,p)+z(eps*v*(H+u*d),u*D2*p,q)
           +z(eps*v*e,D*p2,q2)+z(eps*s*v,D*D2,u))
    gate=((eps*v*H)%p==0 and (eps*v*(H+u*d))%q==0
          and (eps*v*e)%q2==0 and (eps*s*v)%u==0)
    assert (phase.denominator==1)==gate

# A zero numerator in the paired block gives respectively s or t on u.
for s,t,j in product(range(u),range(u),range(1,u)):
    n1,n2,v=0,j,-D*j
    lhs=((t-s)*n1*pow(D,-1,u)+s*v*pow(D*D2,-1,u))%u
    assert lhs==(-s*j*pow(D2,-1,u))%u
    n1,n2,v=j,0,D2*j
    lhs=((t-s)*n1*pow(D,-1,u)+s*v*pow(D*D2,-1,u))%u
    assert lhs==(t*j*pow(D,-1,u))%u

# Same lift at a nonzero physical point on a zero axis forces a long m_lift.
r=31
c=u*r
for x in range(c):
    if x and (x%u==0 or x%r==0):
        for m in range(-min(u,r)+1,min(u,r)):
            assert (p*q*m-x)%c

z0,z1=Q('.28995'),Q('.29005')
s0,s1=Q('.29989'),Q('.300185')
q0,q1=Q('.5624'),Q('.5625')
one,axisx,axisy=[],[],[]
for z,s,q in product([z0,z1],[s0,s1],[q0,q1]):
    h=z+s+q-1
    v4=2*z+7*s+4*h
    one.append((2*z+8*s+2*h)-v4)
    axisx.append((z+9*s+2*h)-v4)
    axisy.append((3*z+7*s+2*h)-v4)
assert max(one)==Q('-.00459')
assert max(axisx)==Q('.00535')
assert max(axisy)==Q('-.01453')
print("one-edge zero gates, single-zero numerator signs, axis exclusions, 24 exact corner comparisons")

