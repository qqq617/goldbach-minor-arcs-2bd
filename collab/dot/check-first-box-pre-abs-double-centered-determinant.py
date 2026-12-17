#!/usr/bin/env python3
from fractions import Fraction as F
from math import gcd
from itertools import product
checks=0
for A,u,d,p,r in [(20,17,11,23,29),(30,23,13,31,37),(42,19,11,29,31)]:
 for g in range(1,u-d+1):
  if (u-d)%g: continue
  ell=(u-d)//g
  assert gcd(A,u*d*p*r)==1 and gcd(dp:=d*p,u*r)==1
  I=pow(dp,-1,u*r)
  m=A*(1+ell*g*p*I)//u
  assert u*m==A*(1+ell*g*p*I)
  assert (u*m-A)%(ell*p)==0 and (d*m-A)%(ell*r)==0
  for k in (-23,-1,0,1,23):
   assert F(k*m,ell*p*r)==F(A*k,u*ell*p*r)+F(A*g*k*I,u*r)
  X=A*g*pow(d,-1,u*r)%(u*r); b0=A*g*pow(dp,-1,u)%u
  for b in range(-2*u*r,2*u*r+1,5):
   if b%u!=b0: continue
   y=(dp*b-A*g)//u; z=p*b
   assert d*z-u*y==A*g and z and y
   assert (y%r==0)==((p*b-X)%(u*r)==0)
   assert y%p!=0
   for j in (-3,-1,1,3):
    zz=z+u*j; yy=y+d*j
    assert d*zz-u*yy==A*g
   checks+=1
print(checks,'exact determinant, unit, and m-phase checks')
