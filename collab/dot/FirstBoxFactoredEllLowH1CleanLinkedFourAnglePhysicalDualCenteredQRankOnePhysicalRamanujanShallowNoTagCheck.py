#!/usr/bin/env python3
"""Exact signed clocks and correlated physical-u no-tag corners."""
from math import gcd
from fractions import Fraction as F
from itertools import product

clocks=classes=nn=0
for Q,Qp,N in ((35,143,5005),(35,55,385),(77,143,1001)):
    assert N%Qp==0
    M=N//Qp
    for f,t in product((6,10,14,15,21,22),(1,2,3,4,6,9)):
        d=f*t
        if gcd(N,d)>1: continue
        Ninv=pow(N,-1,d)
        for Z,A in product(range(1,7),repeat=2):
            if gcd(Z,d)!=1 or gcd(A,d*Qp)!=1: continue
            for nu,V,m in product(range(-3,4),range(-5,6),range(-6,7)):
                if not nu or not V or gcd(nu,Qp*d)!=1: continue
                A0=A*nu*pow(Z,-1,d)%d
                rho=t*m-A0*M*Ninv*V
                carry=Z*Qp*rho+A*nu*V
                assert carry!=0 # 0<|V|<Q' and A,nu units at Q'
                assert (carry-Z*Qp*t*m)%d==0
                for a in range(1,f+1):
                    if f%a: continue
                    assert (carry%(t*a)==0)==(m%a==0)
                    if m%a==0:
                        assert (rho+A*nu*V*pow(Z*Qp,-1,a))%a==0
                        classes+=1
                    clocks+=1
        for a in (1,2,3,5,11):
            for B in range(0,30):
                for j in range(a):
                    count=sum(1 for r in range(-B,B+1) if (r-j)%a==0)
                    assert count<=1+F(2*B,a)
                    nn+=1

first=F('.1543425')
later=F('.0873425')
for C,s,ex1,ex2 in (('.5900',0,'-.006175','-.0059375'),
                     ('.8900',1,'-.0061475','-.0059100')):
    geom=F(C)+F('.0650')+F('1.350')-(8+s)*F('.299890')
    assert first+(geom+F('.0420')-F('.289950'))/4==F(ex1)
    assert later+(geom+F('.0210'))/4==F(ex2)
assert 2*F('.1452')>F('.290050')
print(clocks,classes,nn)
