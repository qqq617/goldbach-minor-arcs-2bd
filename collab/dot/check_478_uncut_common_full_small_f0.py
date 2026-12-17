#!/usr/bin/env python3
from fractions import Fraction as F
from math import gcd
from itertools import product
from collections import Counter
import random
P=10**6
B=(146161,147033,147325,499179,60769,147650)
R=[]
for e in product((-5,5),repeat=6):
 a,b,c,pi,eta,s=[F(n+j,P) for n,j in zip(B,e)]
 nu=a+b+c; h=nu+pi+eta+s-1; fg=nu-pi-eta+s
 R.append((F(139000,P)+h-2*s,3*s-F(1,2)+F(2000,P),
            3*s-F(1,2)+F(1,2)*(F(140000,P)-fg)))
assert tuple(map(max,zip(*R)))==(-F(8153,P),-F(55035,P),-F(2271,2*P))
print('exact aperture and normalized corners:',tuple(map(max,zip(*R))))
rand=random.Random(137478)
N=0
for r,t,w in ((3,5,14),(5,7,33),(7,11,15)):
 for f0 in (1,19,23,53):
  for Ab in (1,13,17**2):
   if gcd(r*t*Ab*w,f0)!=1:continue
   for a in (1,r,t,Ab,rt:=r*t*Ab):
    C=r*t*a*f0
    d=gcd(Ab,C)
    assert a%d==0
    qx=C//d
    coeff=Ab*pow(w,-1,C)%C
    assert coeff%d==0 and gcd(coeff//d,qx)==1
    for _ in range(16):
      z=rand.randrange(1,C)
      if gcd(z,C)!=1:continue
      x=rand.randrange(-30,30); k=rand.randrange(-30,30)
      u=pow(z,-1,C)
      assert F((coeff*x*u+k*z)%C,C)==(F((coeff//d)*x*(u%qx),qx)+F(k*z,C))%1
      assert F((coeff*(x+qx)*u+k*z)%C,C)==F((coeff*x*u+k*z)%C,C)
      N+=1
print('complete C rectangular periods, arbitrary x and k:',N)
