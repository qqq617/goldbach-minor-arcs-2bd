#!/usr/bin/env python3
from collections import Counter
from fractions import Fraction as F
from math import gcd
import random
R=random.Random(478)
hits=0
for r,t,D in ((3,5,14),(5,7,33),(7,11,15)):
 for A in (13,17**2,19*23,13**3):
  for aa in (1,r,t,t*t,A,r*t*A):
   U=r*t*aa
   for f0 in (1,23,101):
    if gcd(f0,U*D*A)!=1:continue
    C=U*f0
    for Ab in (1,A):
     da=gcd(Ab,U); UX=U//da
     assert aa%da==0
     fac=Ab*pow(D*f0,-1,U)%U
     assert fac%da==0 and gcd(fac//da,UX)==1
     Nu,Nk=r*t*7,r*t*13
     assert (U+da*Nu)*(U+Nk)<=aa**2*(r*t+Nu)*(r*t+Nk)
     candidates=range(U) if U<8000 else R.sample(range(U),500)
     zs=[z for z in candidates if gcd(z,U)==1]
     occ=Counter(pow(z,-1,U)%UX for z in zs)
     assert max(occ.values())<=da
     for _ in range(4):
      x=R.randrange(1,25); k=R.randrange(1,25)
      if gcd(x*k,f0)!=1:continue
      z=R.choice(zs)
      zu=R.randrange(f0) if f0>1 else 0
      if gcd(zu,f0)!=1:continue
      zz=(z*f0*pow(f0,-1,U)+zu*U*pow(U,-1,f0))%C
      lhs=F((Ab*x*pow(D,-1,C)*pow(zz,-1,C)+k*zz)%C,C)
      rhs=F((fac//da)*x*(pow(z,-1,U)%UX),UX)+F(k*z*pow(f0,-1,U),U)
      if f0>1:
       rhs+=F((Ab*x*pow(D,-1,f0)*pow(zu,-1,f0)+k*zu)*pow(U,-1,f0),f0)
      assert lhs==rhs%1
      hits+=1
print('exact reduced left periods and mixed unit/nonunit CRT:',hits)
assert max(3*F(s,10**6)-F(1,2)+F(52000,10**6) for s in (147645,147655))==-F(5035,10**6)
print('exact maximum',-F(5035,10**6))
