#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product
from math import gcd
from collections import Counter

def ep(z,p): return Q(z%p,p)
def inv(z,p): return pow(z,-1,p)

nf=0
for r,p,dp in product((43,47),(53,59),(17,19,23,29,31)):
  for h,j,l,a,b in product((-3,-2,-1,1,2,3),range(1,7),range(1,10),(-7,-2,1,5),(-7,-2,1,5)):
    g=j+h
    d=dp-h*l
    u=dp+j*l
    if a==b or not 1<=g<8 or not 1<=d<r or not 1<=u<r: continue
    if d not in (11,13,17,19,23,29,31,37,41) or min(d,dp)<=max(l,g,j): continue
    if gcd(d*u,dp*p*r)!=1: continue
    assert gcd(d,u)==1 and gcd(dp,u)==1
    A=41
    D=a-b
    z=ep(A*(g*a*inv(d*p,u*r)-j*b*inv(dp*p,u*r)),u*r)
    rhs=(ep(A*a*h*inv(p*d*dp,r),r)
         +ep(A*D*h*inv(r*d,dp*p),dp*p)
         +ep(-A*D*inv(r*l*d,p),p)
         +ep(A*D*inv(r*l*u,p),p)
         +Q(A*D*j,u*r*dp*p))
    assert (z-rhs).denominator==1
    nf+=1

np=0
for p,dp,j,k,L in product((17,19,23,29),(2,3,7),range(1,6),range(1,6),range(1,16)):
    if j==k or gcd(L*(dp+j*L)*(dp+k*L),p)!=1: continue
    assert (inv(L*(dp+j*L),p)-inv(L*(dp+k*L),p)
            -(k-j)*inv((dp+j*L)*(dp+k*L),p))%p == 0
    assert (-dp*inv(j,p)+dp*inv(k,p))%p != 0
    np+=1

nm=0
for A,r,u in product(range(2,80),(47,53),(23,26,28,30,31,35)):
    if A%r==0: continue
    c=u*r
    T=gcd(A,c)
    byx=Counter()
    for d,g in product((11,13,17,19,23,29),range(1,7)):
      if d>=u or (u-d)%g: continue
      l=(u-d)//g
      if l>=d: continue
      assert gcd(d,c)==gcd(g,c)==gcd(l,u)==1
      x=A*g*inv(d,c)%c
      assert x%r and gcd(x,c)==T
      assert ((x//T)*d-(A//T)*g)%(c//T)==0
      assert gcd(x//T,c//T)==1 and c//T>=r
      byx[x,g]+=1
      nm+=1
    assert max(byx.values(),default=0)<=1

boxes=tuple(product((Q('.28995'),Q('.29005')),
                    (Q('.29989'),Q('.300185')),
                    (Q('.5624'),Q('.5625'))))
assert max(s/2+Q(3,2)*q-1 for z,s,q in boxes)==Q('-.0061575')
assert max(z+Q(3,2)*s-1 for z,s,q in boxes)==Q('-.2596725')
assert max(Q(3,2)*z+s/2+Q(5,2)*q-2 for z,s,q in boxes)==Q('-.0085825')
assert max(z+Q(5,2)*s-2*q for z,s,q in boxes)==Q('-.0842875')
print(nf,'same-right phase decompositions;',np,'two-pole differences;',nm,
      'artificial-row images;',len(boxes),'exact normalization corners')