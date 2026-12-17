#!/usr/bin/env python3
from fractions import Fraction
from math import gcd

inv=lambda x,m:pow(x,-1,m)
checked=0
for A,ell,u,d in ((2,15,71,41),(2,15,41,71)):
 g=(u-d)//ell
 assert abs(g)==2
 rs=[83,89,97,101,107,109,113,127]
 for r in rs:
  for rp in rs:
   if r==rp:
    continue
   j=rp-r
   B=g*j
   c=u*r*rp
   assert gcd(A*B,c)==1
   for p in range(73,130):
    if gcd(p,c*d)!=1:
     continue
    b=gcd(p,B)
    m=p//b
    B0=B//b
    if not 0<abs(B0)<d:
     continue
    h0=abs(B0)//gcd(abs(B0),abs(g))
    assert j%h0==0
    for w0 in (-3,-1,0,1,3):
     w=A*B*inv(d*p,c)%c+c*w0
     n=(d*p*w-A*B)//c
     assert d*p*w==A*B+c*n and n%b==0
     n1=n//b
     assert d*m*w==A*B0+c*n1 and n1%d!=0
     z=-A*B0*inv(u*n1,d)%d
     assert r*(r+j)%d==z
     assert len([x for x in range(d) if x*(x+j)%d==z])<=2
     assert g*j//B0==b and (A*B0+c*n1)//d%m==0
     checked+=1

assert 2*Fraction(".5625")-1-Fraction(".1255")==-Fraction(".000500")
print(f"{checked} true signed same-left integer content lifts; exact power corner")
