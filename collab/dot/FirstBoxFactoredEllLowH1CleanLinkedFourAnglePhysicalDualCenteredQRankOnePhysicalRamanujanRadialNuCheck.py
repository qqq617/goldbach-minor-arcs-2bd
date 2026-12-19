#!/usr/bin/env python3
"""Original pair phase, two t exclusions, and actual ν unit progression."""
from math import gcd
from fractions import Fraction as F
from itertools import product

phase=excl=cond=0
for Q,Qp,N in ((35,143,5005),(35,55,385),(77,143,1001)):
    A=N//Qp;B=N//Q
    for f,t in product((6,10,15,21),(1,2,3,4,5,7,9,13)):
        d=f*t
        if gcd(N,d)>1:continue
        for Z,Af in product((1,2,5),(1,3,7)):
            if gcd(Z,d)>1 or gcd(Af,Q*Qp*d)>1:continue
            for nu,x0,xp0,ky,kk in product((-3,-1,1,2),(1,2,3),(1,2,3),(-2,1,3),(-3,-1,1)):
                if gcd(nu,d)>1:continue
                xy=x0*ky;xk=xp0*kk
                if gcd(xy,Qp)>1 or gcd(xk,Q)>1:continue
                A0=Af*nu*pow(Z,-1,d)%d
                E=A*xy-B*xk
                left=A0*(xy*pow(Qp,-1,d)-xk*pow(Q,-1,d))
                right=Af*nu*E*pow(Z*N,-1,d)
                assert (left-right)%d==0
                for y in (-5,-1,0,1,5):
                    assert Z*N*y-Af*E!=0
                    phase+=1
                allowed=(nu*x0)%t!=0 and (nu*xp0)%t!=0
                if not allowed:assert ((nu*x0)%t==0 or (nu*xp0)%t==0)
                assert allowed==((x0%t)!=0 and (xp0%t)!=0)
                excl+=1
            for b in range(1,d+1):
                if d%b or any(b%(p*p)==0 for p in (2,3,5,7,11,13,17,19,23)):continue
                a=gcd(b,f);v=b//a
                R=f//a*(t//v)
                assert t%v==0 and gcd(v,f)==1 and d//b==R
                for n in (-3,-1,1,3):
                    assert F(n*b,d)==F(n,R)
                    cond+=1
front=F('.0873425')
assert front-F('.3300')/4-F('.0090')/2-F('.027340')/4==F('-.0064925')
print(phase,excl,cond)
