#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as F
from math import gcd
from random import Random
R=Random(478)
n=0
for _ in range(5000):
 r,s,rp,t=R.sample((3,5,7,11,13,17,19,23),4)
 p=r*s; Po=r*rp; D=s*rp
 f=R.choice((1,r,t,r*t,r*r*t,t*t,r*t*25,r*t*29,t*t*31))
 if gcd(f,D)!=1: continue
 C=r*t*f
 Ab,delta,b=R.sample((29,31,37,41,43),3)
 v=R.choice([j for j in range(1,p) if gcd(j,p)==1])
 g=R.randrange(1,min(r,rp,t))
 z=R.randrange(1,C)
 if gcd(z,C)!=1: continue
 ep=R.choice((-1,1))
 h1=s*Ab*pow(D,-1,C)*pow(z,-1,C)-t*f*b*pow(delta*v,-1,p)
 h2=rp*z-t*f*ep*pow(g,-1,Po)
 h1=h1%(C*s)+R.randrange(-2,3)*C*s
 h2=h2%(C*rp)+R.randrange(-2,3)*C*rp
 assert (h1*h2-Ab)%(t*f)==0
 kap=(h1*h2-Ab)//(t*f)
 A1=delta*v*h1+t*f*b; A2=g*h2+ep*t*f
 A3=delta*v*g*kap+ep*delta*v*h1+g*b*h2+ep*t*f*b
 assert A1%s==A2%rp==A3%r==0
 assert A1*A2==delta*v*g*Ab+t*f*A3
 assert A2!=0 and (h2+t*f*ep*pow(g,-1,Po))//rp%C==z
 assert len([w for w in range(r) if (delta*w*(g*kap+ep*h1)+b*A2)%r==0])<=1
 assert len([w for w in range(s) if (delta*w*h1+t*f*b)%s==0])<=1
 n+=1
print('mixed local carrier/f-sharing cases:',n)

for r,s in ((3,5),(5,11),(13,17)):
 p=r*s
 for v in range(p):
  if gcd(v,p)!=1:continue
  weights={ell:2*ell*ell+1 for ell in range(-p,p+1)}
  aa=[0]*p; bb=[0]*p
  for ell,w in weights.items():
   h=ell*v%p
   if gcd(ell,p)==1: aa[h]+=w
   for e,mu in ((1,1),(r,-1),(s,-1),(p,1)):
    if ell%e==0:
     # Removing e scales the local Fourier modulus p/e, not its residue.
     assert h==((ell//e)*v*e)%p
     bb[h]+=mu*w
  assert aa==bb
print('exact four digit powers and signs with closed signed support')
P=10**6
B=(146161,147033,147325,499179,60769,147650)
M=[]
for e in product((-5,5),repeat=6):
 a,b,c,pi,eta,s=[F(i+j,P) for i,j in zip(B,e)]
 nu=a+b+c; h=nu+pi+eta+s-1
 f2=nu+s-h+F(1500,P)
 M.append((f2+2*s-1,f2+s-1))
assert tuple(map(max,zip(*M)))==(-F(263128,P),-F(410783,P))
print('exact zero-branch corners:',tuple(map(max,zip(*M))))
