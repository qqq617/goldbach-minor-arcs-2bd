#!/usr/bin/env python3
"""Exact offset and whole-grid tests for the genuinely moving right tag."""
from fractions import Fraction as F
from math import gcd
from itertools import product

def crt(x,U,y,V): return (x+U*((y-x)*pow(U,-1,V)%V))%(U*V)
def e(x): return x%1

offsets=grids=prog=0
for p,U,V in ((5,7,11),(7,5,11),(11,5,7)):
    P=U*V;Qp=p*V
    for z,zp in ((-1,2),(2,-1),(0,1),(1,0)):
        X1,R1=1,-crt(z,U,zp,V);X2,R2=0,P
        lp=[(R+z*X)*pow(z-zp,-1,p)%p for X,R in ((X1,R1),(X2,R2))]
        for q,j in [(q,j) for q in (p,V) for j in range(q)]:
            Delta=Qp//q*j
            t1,t2=[crt(X*Delta*pow(U,-1,V),V,L*Delta*pow(U,-1,p),p)
                   for X,L in zip((X1,X2),lp)]
            dh=F(-(R2*t1-R1*t2),V);du=F(-(X1*t2-X2*t1),V)
            assert dh.denominator==du.denominator==1
            assert (dh-z*du)%(p*U)==0 and (dh+Delta-zp*du)%Qp==0
            for uy,uk,cuy in product(range(-2,3),repeat=3):
                wy=uy+du;wk=uk-du;Cy=cuy+du
                assert wy-Cy==uy-cuy and wk+Cy==uk+cuy
                offsets+=1

for f in (6,10,15,21,30,35):
    for q in (7,11,13,17,19):
        if gcd(f,q)>1: continue
        for M in (-2,-1,1,2):
            U=f*M
            for a in range(1,f+1):
                if f%a: continue
                for center,zeta in product((F(-3,7),F(0),F(5,8)),range(a)):
                    g={e((center-zeta)/a+F(j*U,a*q)) for j in range(q)}
                    assert len(g)==q
                    grids+=1

for f,G,W in product((6,10,15,21,30,35),range(1,61),(25,50,101)):
    m=f*G//gcd(f,G)
    n=2*W//m-(W-1)//m
    if n:
        assert f*n<=3*F(W*gcd(f,G),G)
    prog+=1

for C,s,x,y in (('.590',0,'-.0059375','-.0421600'),('.890',1,'-.0059100','-.0421325')):
    raw1=F(C)+F('.065')+F('1.350')-(8+s)*F('.299890')+F('.021')
    raw2=F(C)+F('.065')+F('1.350')-(9+s)*F('.299890')+F('.042')
    assert F('.0873425')+raw1/4==F(x)
    assert F('.1543425')-F('.134')/4+raw2/4==F(y)
print(offsets,grids,prog)
