#!/usr/bin/env python3
"""Finite CRT, divisibility-energy, and exact corner guards for prime-d physical Q."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,prod

trans=char=energy=zero_digits=gt=all_zero=partial=0
for d,Q,ps in ((5,7,(11,13,17)),(7,5,(11,13,17)),(13,17,(19,23,29))):
    P=prod(ps);m=P*Q
    X=F(d*m,37); M=X/P; Lell=F(m,41*37); Z0=d*m/Lell
    assert (M*Lell/X)*(Z0/Q)/(d*P)==F(1,P)
    for v in range(-57,58):
        if gcd(v,d*P)!=1:continue
        bd=v*pow(P,-1,d)%d
        bs=[v*pow(d*(P//p),-1,p)%p for p in ps]
        for xi,y in product((-2,0,1,4),(-3,0,1,2)):
           for a in ((-1,0,1),(-2,0,2),(1,1,1)):
              ac=sum(a_i*P//p*pow(P//p,-1,p) for p,a_i in zip(ps,a))%P
              x=F(bd*xi*pow(Q,-1,d),d)+sum(F(b*d*y*x,p) for b,p,x in zip(bs,ps,a))
              w=F(v*xi*pow(P*Q,-1,d),d)+F(v*y*ac,P)
              assert (x-w)%1==0
              trans+=1
    g=next(g for g in range(2,d) if len({pow(g,j,d) for j in range(d-1)})==d-1)
    log={pow(g,j,d):j for j in range(d-1)}
    for t,x in product(range(1,d),repeat=2):
        freq=(log[x]-log[t])%(d-1)
        coeffs=[0]*(d-1)
        for j in range(d-1): coeffs[(j*freq)%(d-1)]+=1
        # Geometric orthogonality at (d-1)th roots, including the rational constant.
        if t==x: assert coeffs==[d-1]+[0]*(d-2)
        else: assert any(coeffs) and all(sum(coeffs[r::gcd(freq,d-1)])==0
                   for r in range(gcd(freq,d-1)) if r)
        char+=1
for ps in ((5,7,11),(7,11,13),(11,13,17)):
    P=prod(ps)
    by_v=defaultdict(list)
    KK=(3,2,4)
    Ymax=min(p*q for i,p in enumerate(ps) for q in ps[i+1:])-1
    for ks in product(*(range(-K,K+1) for K in KK)):
       B=sum(k*(P//p) for k,p in zip(ks,ps))
       if B==0:continue
       for y in range(-Ymax,Ymax+1):
          if y==0 or B%y:continue
          v=B//y
          if gcd(v,P)!=1:continue
          for p,k in zip(ps,ks):
             if k==0:
                assert y%p==0
                zero_digits+=1
          assert sum(k==0 for k in ks)<=1
          by_v[v].append((y,ks))
    for v,rows in by_v.items():
      for (y,ks),(yp,kps) in product(rows,repeat=2):
          g=gcd(y,yp)
          u,up=y//g,yp//g
          ts=[]
          for p,k,kp in zip(ps,ks,kps):
              assert (up*k-u*kp)%p==0
              t=(up*k-u*kp)//p
              if g%p==0: assert k==kp==t==0;gt+=1
              if t==0 and k==0:
                  assert kp==0 and g%p==0
                  partial+=1
              ts.append(t)
          assert sum(ts)==0
          if all(t==0 for t in ts):
              gk=gcd(*ks)
              assert (yp*gk)%abs(y)==0
              all_zero+=1
          energy+=1
sets=[(".29989",".300185"),(".28995",".29005"),(".5624",".5625"),
      (".2899",".2903"),("0",".0054"),("0",".00275"),("0",".023"),
      ("0",".0100"),("0","1")]
bound={}
N=0
for s,z,q,B,b,g,h,l,ic in product(*(map(F,t) for t in sets)):
    N+=1
    K=(s/2,z+q+s-1)[int(ic)]
    W=z-g; Y=h+B-b; LL=2*s+b-B-h+K+l
    base=(s+K-B+l)/2-3*b/2-2*g
    red=(W-s-LL)/4
    vals={"principal and d|y":base-W/2,
          "energy diagonal":base+red+l/2+(LL-(3*K+l))/4,
          "energy nonzero":base+red+l+3*max(0,Y-s)/4,
          "coherent zero carrier":(s+K-B-W)/2-3*b/2-2*g+l,
          "nonzero j and tau error":h/2-2*b-2*g-K/2+l,
          "unmasked harmonic":(K-B+l)/2-3*b/2-2*g,
          "L over W^2":LL-2*W,"S over W^2":s-2*W,"Y over S^2":Y-2*s}
    for k,v in vals.items():bound[k]=max(bound.get(k,-100),v)
expect={"principal and d|y":"-.058515","energy diagonal":"-.027414375",
        "energy nonzero":"-.0086175","coherent zero carrier":"-.053515",
        "nonzero j and tau error":"-.0534725","unmasked harmonic":"-.0635825",
        "L over W^2":"-.095895","S over W^2":"-.274215","Y over S^2":"-.28648"}
assert all(bound[k]==F(v) for k,v in expect.items()),bound
print("finite:",trans,char,energy,zero_digits,gt,all_zero,partial)
print(N,"exact corners:",{k:str(v) for k,v in bound.items()})
