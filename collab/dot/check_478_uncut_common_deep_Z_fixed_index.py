#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
P=10**6
B=(146161,147033,147325,499179,60769,147650)
theta=F(7,64); ztop=F(94000,P)
R=[]
for eps in product((-5,5),repeat=6):
 a,b,c,pi,e,s=[F(n+j,P) for n,j in zip(B,eps)]
 nu=a+b+c; h=nu+pi+e+s-1
 x0=8*s-1
 base=4*s-F(1,2)+F(1000,P)
 sparse=3*s+pi+e-1+F(500,P)+theta-ztop-F(145153,2*P)
 assert 2*ztop>x0
 R.append((base,base-ztop+theta*(2*ztop-x0),sparse))
assert tuple(map(max,zip(*R)))==(F(91620,P),-F(21,12800),-F(107557,2*P))
print('exact fixed-index regular base, exceptional and sparse unit error:',tuple(map(max,zip(*R))))

# Formal inverse-Hecke coefficients and the actual Hecke-divisor product.
def divisors(n):return [d for d in range(1,n+1) if n%d==0]
def moebius(n):
 r=1; j=2
 while j*j<=n:
  if n%j==0:
   n//=j
   if n%j==0:return 0
   r=-r
  j+=1
 return -r if n>1 else r
tests=0
for A,x in product(range(1,80),repeat=2):
 dd={}
 for d in divisors(gcd(A,x)):
  for e in divisors(gcd(A//d,x//d)):
   y=A*x//(d*e)**2
   dd[y]=dd.get(y,0)+moebius(d)
 assert dd.pop(A*x)==1 and not any(dd.values())
 tests+=1
print('actual three-join fixed-index inverse identities:',tests)
