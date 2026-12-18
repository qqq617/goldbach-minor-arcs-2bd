#!/usr/bin/env python3
"""Exact literal h=0 graph, artificial axes and terminal normalization."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                        for j in range(2)) for i in range(2))
W=((0,1),(-1,0))
N=0
for p,r,t1,t2 in ((5,7,11,13),(7,11,5,13)):
    R=r*t2; C=r*p
    for A,d0,k in product((103,6),(1,2,3,p,p*2),(-3,-2,-1,1,2,3)):
        if gcd(A,k)!=1: continue
        Cp=t1*d0; q=p*Cp
        assert gcd(Cp,R)==1
        for l in range(-2*Cp,2*Cp+1):
          if (Cp+k*l)%t2: continue
          V=Cp+k*l
          x=(l+Cp*pow(k,-1,p*t2))*pow(t2,-1,q)%q
          assert (gcd(x,q)==1)==(gcd(l,Cp)==1 and V%p!=0)
          for j in range(-2*Cp,2*Cp+1):
            if (j*l-A)%Cp:continue
            D=(j*l-A)//Cp
            assert not (j%r==0 and Cp%r==0)
            assert not ((j+k*D)%p==0 and V%p==0)
            good=gcd(j*Cp,r)==gcd((j+k*D)*V,p)==gcd(l,Cp)==1
            if gcd(x,q)==1:
                yr=(j-r*A*pow(R*x,-1,q))%(r*q)
                raw=yr%Cp==0 and gcd(yr//Cp,C)==1
            else:raw=False
            assert raw==good
            for d in range(1,gcd(l,Cp)+1):
              if gcd(l,Cp)%d:continue
              assert A%d==0
              m=((j,Cp),(D,l)); md=((j,Cp//d),(D,l//d))
              assert mm(mm(W,m),W)==mm(mm(mm(W,md),W),((d,0),(0,1)))
            N+=1
S=tuple(map(F,(".147645",".147655")))
G=tuple(map(F,(".027200",".028250")))
E=max(F(5,2)*s+g/2-F(1,2)+F(7,64)+64*F(".000050") for s,g in product(S,G))
assert E==F("-.0041625")
print("exact literal h=0 graph and axis cases",N,"relative",E)
