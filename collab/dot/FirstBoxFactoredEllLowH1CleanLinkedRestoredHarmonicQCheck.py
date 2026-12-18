#!/usr/bin/env python3
"""Exact dP Fourier / block CRT, divisor readback and normalized powers."""
from fractions import Fraction as F
from itertools import product
from math import gcd,prod
from random import Random

# The first partition is all singletons, the next three are the equality pairs,
# and the last a single all-equal block. Keep the coefficients from exact IE.
partitions=(((0,),(1,),(2,)),((0,1),(2,)),((0,2),(1,)),((1,2),(0,)),((0,1,2),))
mult=(1,-1,-1,-1,2)
for A in product(range(-2,3),repeat=3):
    assert sum(c*all(len({A[i] for i in I})==1 for I in Pi)
               for c,Pi in zip(mult,partitions))==int(len(set(A))==3)

forms=fin=blocks=readbacks=props=0
for d,Q,ps in ((4,5,(7,11,13)),(9,5,(7,11,13)),(20,7,(11,13,17))):
    P=prod(ps);m=P*Q
    for v in range(-150,151):
       if gcd(v,d*P)!=1:continue
       u=v*pow(P,-1,d)%d
       bs=[v*pow(d*(P//p),-1,p)%p for p in ps]
       assert gcd(u,d)==1 and all(b for b in bs)
       for Z in (-7,0,1,8):
          assert (F(u*Z,d)+sum(F(b*Z,p) for b,p in zip(bs,ps))-F(v*Z,d*P))%1==0
          fin+=1
       for y,xi in product((-3,-1,1,2,7),(-2,-1,1,2)):
          if gcd(y,d)>1:continue
          for Pi in partitions:
             As=[-2,1,2]
             PIs=[prod(ps[i] for i in I) for I in Pi]
             a=[As[j] for j in range(len(Pi)) for _ in Pi[j]]
             terms=[(I,As[j],Pb) for j,(I,Pb) in enumerate(zip(Pi,PIs))]
             lhs=sum(F(bs[i]*Q*d*y*val,ps[i]) for I,val,Pb in terms for i in I)
             rhs=sum(F(v*Q*y*pow(P//Pb,-1,Pb)*val,Pb) for I,val,Pb in terms)
             assert (lhs-rhs)%1==0
             assert (F(u*xi,d)-F(v*xi*pow(P,-1,d),d))%1==0
             forms+=1
    E=F(1201,17);R=19
    X=F(m*d)/E; M=X/P; Lell=F(m)/(R*E)
    Z0=d*m/Lell
    assert (M*Lell/X)*(Z0/(d*P))/Q==F(1,P)
    props+=1

rng=Random(17420)
for Q,ps in ((97,(101,103,107)),(101,(97,103,107))):
    P=prod(ps)
    J=45
    for Pi in partitions:
        PIs=[prod(ps[i] for i in I) for I in Pi]
        for _ in range(12000):
            ks=[rng.randint(-(Pb//J),Pb//J) for Pb in PIs]
            B=sum(k*(P//Pb) for k,Pb in zip(ks,PIs))
            if B==0 or B%Q:continue
            w=B//Q
            y=1 if rng.randrange(2) else -1
            v=w//y
            assert abs(B)<P/2 and abs(v*Q*y)<P/2
            for Pb,k in zip(PIs,ks):
                assert (k-v*Q*y*pow(P//Pb,-1,Pb))%Pb==0
                blocks+=1
            assert B==v*Q*y and v and y and B%Q==0
            readbacks+=1

sets=[(".29989",".300185"),(".28995",".29005"),(".5624",".5625"),
      (".2899",".2903"),("0",".0054"),("0",".00275"),("0",".023"),
      ("0",".055"),("0","1")]
mx=-100
num=0
for sig,z,q,B,b,g,h,lam,I in product(*(map(F,t) for t in sets)):
    K=(sig/2,z+q+sig-1)[int(I)]
    older=h/2-2*b-2*g+sig/2-K+lam/2
    raw=b+3*K-h-B-sig
    exp=(K-B+lam)/2-3*b/2-2*g
    assert exp==older+raw/2
    mx=max(mx,exp)
    num+=1
assert mx==F("-.0410825")
print("checked phases, groups, blocks, true divisor readbacks, exact prefactors:", fin,forms,blocks,readbacks,props)
print(num,"exact corners, maximum",mx)
