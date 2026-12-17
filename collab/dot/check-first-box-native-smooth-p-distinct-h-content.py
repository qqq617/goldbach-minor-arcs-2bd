#!/usr/bin/env python3
from fractions import Fraction
from math import gcd

inv=lambda a,m:pow(a,-1,m)
rlist=(83,89,97,101,107,109)
calls=shared_bad_p=0
for A,ell,u,d,dp in [(2,15,71,41,11),(2,15,41,71,11),(2,15,71,11,41)]:
    g,gp=(u-d)//ell,(u-dp)//ell
    h=gp-g
    D=d*dp
    assert h!=0
    for r in rlist:
      for rp in rlist:
        if r==rp:
            continue
        c=u*r*rp
        B=g*dp*rp-gp*d*r
        assert gcd(B,D)==1 and gcd(B,r*rp)==1
        for p in range(73,170):
          if gcd(p,c)!=1:
            continue
          b=gcd(p,B);m=p//b;B0=B//b
          assert gcd(b,D)==1
          shared_bad_p+=gcd(p,D)>1
          for shift in (-3,-1,0,1,3):
            w=A*B*inv(D*p,c)%c+c*shift
            n=(D*p*w-A*B)//c
            assert D*p*w==A*B+c*n and n%b==0
            n1=n//b
            assert n1%D==-A*B0*inv(c,D)%D
            assert gcd(n1,D)==1
            assert b*n1*r%d==A*h%d
            assert b*n1*rp%dp==A*h%dp
            N=(A*B0+c*n1)//D
            assert N and N==m*w and N%m==0
            calls+=1
assert shared_bad_p>0
z,q,h0=map(Fraction,(".29005",".5625",".022"))
assert z+3*q-2+h0==-Fraction(".000450")
assert 2*q-2+1-Fraction(".1255")==-Fraction(".000500")
print(f"{calls} distinct-left signed lift reductions, {shared_bad_p} tested p sharing a left prime but b unit, and exact corners")
