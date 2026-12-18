#!/usr/bin/env python3
"""Exact four IE arithmetic on the two true r-marked choices."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def crt(x,m,y,n):
    assert gcd(m,n)==1
    return x+(y-x)*pow(m,-1,n)%n*m
def inv(x,n):return pow(x,-1,n)
A=103
N=0
for p,r,t1,t2 in ((5,7,11,13),(7,11,5,13),(11,5,13,7)):
  C=p*r
  R0=r*r*t2
  Q=p*p*R0
  for beta,k in product((False,True),(-3,-2,-1,1,2,3)):
    Mnu=t2 if beta else r*t2
    iota=r if beta else 1
    for a0 in range(1,abs(k)+1):
      if k%a0: continue
      M=t1*a0
      for b in (1,2,3):
        NN=M*b
        if gcd(NN,p*R0)!=1:continue
        for x in range(1,NN):
          if gcd(x,NN)!=1:continue
          for z in range(-p,p+1):
            if gcd(z,C)!=1:continue
            for u,v in product((0,1),repeat=2):
              jn=C*A*inv(Q*x,NN)%NN
              jr=NN*inv(z,r)%r
              j=crt(jn,NN,jr,r)
              if u==0:
                jp=(NN*inv(z,p)+A*k*inv(NN,p))%p
                j=crt(j,NN*r,jp,p)
                assert ((j*NN-A*k)*z-NN*NN)%p==0
              ell=crt(Mnu*p**v*x%NN,NN,-NN*inv(iota*k*p**(1-v),Mnu),Mnu)
              assert (p**(1-v)*iota*j*ell-A)%NN==0
              carrier=NN+iota*k*p**(1-v)*ell
              assert carrier%Mnu==0 and carrier!=0
              assert j%r and ell%t2
              if p**(1-v)*iota*j*ell==A: assert not beta and v==1
              if not beta: assert carrier%r==0
              N+=1
S=tuple(map(F,(".147645",".147655")))
G=tuple(map(F,(".027200",".028250")))
assert min(F(1,2)-2*s for s in S)>F(".20")
assert min((1-g)/2-2*s for s,g in product(S,G))>F(".19")
assert max(F(1,2)+(s+g)/2 for s,g in product(S,G))==F(".5879525")
assert max(g-s for s,g in product(S,G))==F("-.119395")
# Exponent of S in C Mnu/(p sqrt(R0) sqrt(I) S),
# then multiply the h-prime factor, before replacing Y by G S U0.
for m,h in ((1,-1),(2,-2)):
   assert (2+m-1-F(3,2)-F(1,2)-1)+h==-2
print("true beta/zero four-IE cases",N,"worst relative",F("-.119395"))
