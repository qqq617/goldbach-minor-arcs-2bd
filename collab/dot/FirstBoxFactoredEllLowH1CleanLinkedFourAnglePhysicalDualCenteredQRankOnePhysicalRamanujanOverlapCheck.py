#!/usr/bin/env python3
"""Exact fresh physical-u overlap counts and signed nonzero carriers."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def ds(n): return [a for a in range(1,n+1) if n%a==0]
def mu(n):
    s=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p;s=-s
            if n%p==0:return 0
        p+=1
    return -s if n>1 else s

def B(f,x): return sum((F(mu(f//a)*a,f) for a in ds(f) if x%a==0),F(0))

weights=ap=car=width=0
for f in (6,10,15,21,30,42):
    for E in (f,2*f,3*f+1):
        for u in range(-2*f,2*f+1):
            truth=sum((abs(B(f,u+r)) for r in range(-E,E+1)),F(0))/(2*E+1)
            major=sum((F(a,f)*F(1+F(2*E,a),2*E+1) for a in ds(f)),F(0))
            assert truth<=major<=F(2*len(ds(f)),f)
            weights+=1

for p,q in ((3,5),(5,7),(7,11)):
    for T in (p*q,p*q+2,2*p*q):
        for b,c,H in product(range(p),range(q),(-3,0,4)):
            for active1,active2 in product((False,True),repeat=2):
                n=sum(1 for r in range(-T,T+1)
                      if (not active1 or (H+r-b)%p==0) and (not active2 or (H+r-c)%q==0))
                factor=F(n,2*T+1)/(1 if active1 else p)/(1 if active2 else q)
                assert factor<=F(2,p*q)
                ap+=1

for f,t,p in product((6,10,15),(1,2,3,4,7,9),(5,7,11,13)):
    d=f*t
    if gcd(d,p)>1:continue
    for nu,r0,xi,z,h,u in product((-2,-1,1,2),range(-3,4),range(1,5),range(-2,3),(-2,0,2),(-3,0,3)):
        if nu*xi%t==0:continue
        A0=nu%d
        P=d*h-A0-d*u*z
        D=d*u*r0+f*xi*(d*h-A0)
        assert P!=0 and D!=0
        if P%p==0 and (r0+f*xi*z)%p==0: assert D%p==0
        car+=1

for L1,L2 in product(range(1,13),repeat=2):
    assert F(min(L1,L2),L1*L2)==F(1,max(L1,L2))
    width+=1
front=F('.0873425')
assert front-2*F('.299890')/4==F('-.0626025')
assert front-(F('.299890')+F('.075155'))/4==F('-.00641875')
assert (F('.0085')-F('.1340'))/2==F('-.06275')
print(weights,ap,car,width)
