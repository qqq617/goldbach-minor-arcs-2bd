#!/usr/bin/env python3
"""Exact finite verification of all-s and missing-Q fusion on real-scaled test weights."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
Q=7
pp=(11,13,17)
P=prod(pp)
all_masks=[(prod(p for i,p in enumerate(pp) if mask>>i&1),(-1)**mask.bit_count())
           for mask in range(8)]
rows=fused=ram=maskcount=0
for d in (4,5,8,9,16,25):
    assert gcd(P*Q,d)==1
    for y in (-Q,-3,-1,1,3,Q):
      if gcd(y,d)>1:continue
      for tau in range(d):
        for xi in (-2,-1,1,2):
          if xi%d==0:continue
          for aa in ((-1,0,1), (-2,0,2), (1,-1,-2)):
            lhs=F(0)
            # Compact signed arch, with exact scaled argument and legitimate tau variation.
            def arch(zs, tau0):
                return (1+zs*F(2,23)+zs*zs*F(1,100))*(1+F(tau0,d))*F(1,17+abs(y))
            for eps in (0,1):
                f=Q**eps
                for Z0 in range(-9*f,9*f+1):
                    if (Z0+f*xi*pow(Q,-1,d)-f*y*tau)%d:continue
                    D=[Z0+f*d*y*a for a in aa]
                    sub=sum(F(sign,sA) for sA,sign in all_masks
                            if all(sA%p==0 or C%p==0 for p,C in zip(pp,D)))
                    prod_center=prod(F(int(C%p==0))-F(1,p) for p,C in zip(pp,D))
                    assert sub==prod_center
                    lhs+=F((-1)**eps,f)*sub*arch(F(Z0,f)-y*tau,tau)
                    rows+=1
            rhs=F(0)
            for Z in range(-9*Q,9*Q+1):
                if (Z+xi-Q*y*tau)%d:continue
                D=[Z+Q*d*y*a for a in aa]
                ctr=prod(F(int(C%p==0))-F(1,p) for p,C in zip(pp,D))
                rhs+=(int(Z%Q==0)-F(1,Q))*ctr*arch(F(Z,Q)-y*tau,tau)
                if Z%Q==0 and y%Q:
                    assert gcd(Z,d*y)==gcd(Z//Q,d*y)
                    assert [C==0 for C in D]==[Z//Q+d*y*a==0 for a in aa]
                    maskcount+=1
            assert lhs==rhs
            fused+=1
def mobius(n):
    m=n; sign=1
    for p in range(2,n+1):
        if p*p>m:break
        if m%p==0:
            m//=p;sign=-sign
            if m%p==0:return 0
    return -sign if m>1 else sign
for d in (4,5,8,9,16,25):
 for y,xi,Z in product(range(-6,7),(-2,-1,1,2),range(-25,26)):
    if gcd(y,d)!=1:continue
    lhs=sum(F(mobius(a),a) for a in range(1,d+1) if d%a==0 for t in range(a)
        if (Z+xi-Q*y*(d//a)*t)%d==0)
    rhs=F(sum(g*mobius(d//g) for g in range(1,d+1) if d%g==0 and (Z+xi)%g==0),d)
    assert lhs==rhs
    ram+=1
print("finite common arch:",rows,fused,ram,maskcount)
