#!/usr/bin/env python3
from fractions import Fraction
from math import gcd
from collections import Counter

inv=lambda a,m: pow(a,-1,m)
checks=0
for u,r,rp in [(11,13,17),(11,17,19),(13,17,23)]:
 c=u*r*rp
 for a,b,bp in [(1,2,-3),(2,-4,1)]:
  theta=a*r*rp+b*u*rp-bp*u*r
  for nu in [0,1,-1,u,r,rp,u*r,u*rp,r*rp,c,-c]:
   for x in range(1,c):
    if gcd(x,c)!=1:
     continue
    global_=Fraction(nu*x+theta*inv(x,c),c)
    local=sum(Fraction(nu*inv(c//q,q)*(x%q)+B*inv(x,q),q) for q,B in ((u,a),(r,b),(rp,-bp)))
    assert (global_-local)%1==0
    checks+=1

# Exact Parseval finite exponents: sums over j kill x!=x', leaving
# r copies of the full x-unit pair phase at the injective d-packet.
ell,u,r,k,A=3,13,41,2,5
ds=[7,19,31]
assert all(d%ell==u%ell for d in ds)
bs=[A*k*inv(ell,r)*(inv(d,r)-inv(u,r))%r for d in ds]
assert len(set(bs))==len(ds) and 0 not in bs
seen=Counter()
for x in range(1,r):
 for j in range(r):
  seen[(j*x)%r]+=1
assert set(seen.values())=={r-1}

z,sigma,q=map(Fraction,(".29005",".300185",".5625"))
assert sigma+3*q-2==-Fraction(".012315")
assert Fraction(3,2)*z+Fraction(1,2)*sigma+Fraction(5,2)*q-2==-Fraction(".0085825")
print(f"{checks} exact signed three-local CRT summands, injective AP frequencies, and exact power corners")
