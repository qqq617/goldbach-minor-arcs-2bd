#!/usr/bin/env python3
"""Finite arithmetic behind the one odd Kummer phase; not a proof of Weil."""
from fractions import Fraction as F
from itertools import product
from math import tau
import cmath

u,p,q,a,b=13,17,19,23,29
D,D2=p*q,a*b
def frac(n,d,m):
    return F(n*pow(d,-1,m)%m,m)

ncase=0
for t,h,d,v,r in product(range(u),range(-2,3),range(1,4),range(-3,4),[1,13,29,31]):
    H=u*h-t
    lhs=frac(r*v*H,u*D2*q,p)+frac(r*v*H,D*D2,u)
    rhs=frac(r*v*H,D2*q,u*p)
    assert (lhs-rhs).denominator==1
    lhs=frac(r*v*(H+u*d),u*D2*p,q)+frac(r*v*H,D*D2,u)
    rhs=frac(r*v*(H+u*d),D2*p,u*q)
    assert (lhs-rhs).denominator==1
    for prime,T,Z in [(p,D2*q,H),(q,D2*p,H+u*d)]:
        nu = (-v*Z*pow(T,-1,u*prime))%(u*prime)
        assert (T*nu+v*Z)%prime==0
        if v*Z and T*nu+v*Z==0:
            assert (v*Z)%a==0
        ncase+=1


# A zero numerator in the spectator cluster: use the surviving denominator
# in beta, and exactly track the t phase in the x-u completion.
p3,q3,p4,q4=31,37,41,43
D3,D4=p3*q3,p4*q4
for t,j,r in product(range(u),range(-3,4),[1,23,41]):
    for n3,n4 in [(0,r*j),(r*j,0)]:
        beta=j*pow(D3,-1,u) if n4==0 else -j*pow(D4,-1,u)
        phase=(-t*n3*pow(D3,-1,u)+r*t*beta)%u
        if n4==0:
            assert phase==0
        else:
            assert phase==(r*t*beta)%u

# Check the exact sum of nonprincipal Gauss coefficients (small prime).
p=7
generator=3
log={pow(generator,j,p):j for j in range(p-1)}
def chi(order,x):
    x%=p
    if not x:
        return 0
    return cmath.exp(1j*tau*order*log[x]/(p-1))
gauss={k:sum(chi(k,x)*cmath.exp(1j*tau*x/p) for x in range(p))
       for k in range(1,p-1)}
for C,m,Dx in product(range(p),range(p),range(1,p)):
    y=C*m*pow(Dx,-1,p)%p
    lhs=sum(gauss[k]*chi(k,y).conjugate() for k in gauss)/(p-1)
    rhs=(cmath.exp(1j*tau*y/p)+1/(p-1)) if y else 0
    assert abs(lhs-rhs)<1e-12

for H,H0,S,N in [(F('.152735'),F('.150035'),F('.300185'),F('.28995'))]:
    for l1,l2,l3,l4,m2,m4 in product([H,H0],repeat=6):
        if m2>l2 or m4>l4:
            continue
        p1,p3=max(l1,l2),max(l3,l4)
        xi=max(p1-m2,p3-m4)
        assert m2+m4+p1+p3+xi <=4*H
        # If integrating the odd n-cap directly in the bilinear h=m a step:
        assert m2+max(l1-l2,0)<=p1
        for m1 in [H,H0]:
            if m1>l1:
                continue
            small_v=S+p1-N
            ma=2*S-N-m1
            assert (S-ma-small_v)/2<=N-S
            assert -ma/2<=N-S

vertices=list(product([F('.28995'),F('.29005')],
                      [F('.29989'),F('.300185')],
                      [F('.5624'),F('.5625')]))
assert max(s-z for z,s,q in vertices)==F('.010235')
assert max(z+2*s+2*q-2 for z,s,q in vertices)==F('.015420')
print(ncase,"odd-cluster CRT gates, all nonprincipal Gauss sums and mixed count envelopes")

