#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
P=10**6
B=(146161,147033,147325,499179,60769,147650)
assert max(3*F(B[-1]+v[-1],P)-F(1,2)+F(52000,P)
           for v in product((-5,5),repeat=6))==-F(5035,P)
print('exact selected-family exponent',-F(5035,P))

def U(q):
 return [x for x in range(q) if gcd(x,q)==1]
N=0
for t,c0,D in ((3,25,14),(5,21,22),(7,45,13),(11,14,15)):
 C=t*c0
 for x,k,A in product(range(1,8),repeat=3):
  if gcd(A*x*k,c0)!=1 or gcd(A,t)!=1:continue
  B=A*x*pow(D,-1,C)%C
  # Match individual CRT root phases, including x=0 or k=0 mod t.
  for a,b in product(U(t),U(c0)):
   z=(a*c0*pow(c0,-1,t)+b*t*pow(t,-1,c0))%C
   assert F(B*pow(z,-1,C)+k*z,C)%1 == (
       F((B*pow(a,-1,t)+k*a)*pow(c0,-1,t),t)
       +F((B*pow(b,-1,c0)+k*b)*pow(t,-1,c0),c0))%1
  # Unit A argument of the c0 factor can move into k by permuting root x.
  m=B*pow(t,-1,c0)%c0
  n=k*pow(t,-1,c0)%c0
  assert sorted((m*pow(z,-1,c0)+n*z)%c0 for z in U(c0))==sorted(
      (pow(y,-1,c0)+m*n*y)%c0 for y in U(c0))
  assert m*n%c0==A*x*k*pow(D*t*t,-1,c0)%c0
  N+=1
print('complete mixed prime/complementary CRT cases:',N)
for t in (2,3,5,7,11,13):
 for X in range(1,33):
  for z in range(-2*t,2*t):
   assert max(sum(1 for n in range(z,z+X+1) if n%t==a) for a in range(t))<=1+X//t
print('short residue occupancy including closed endpoints')
