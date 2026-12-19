#!/usr/bin/env python3
"""Exact content-tag line shifts, both coefficient offsets, and divided clock."""
from fractions import Fraction as F
from math import gcd
from itertools import product

def crt(x,U,y,V): return (x+U*((y-x)*pow(U,-1,V)%V))%(U*V)
def det(x,y): return x[0]*y[1]-x[1]*y[0]
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def mul(a,x): return (a*x[0],a*x[1])

geom=grid=harm=clock=0
for p,U,V in ((0,35,77),(5,7,11),(7,5,11),(11,7,5)):
    if not p:
        Q,Qp=U,V
        if gcd(Q,Qp)>1:
            Q=39
    else: Q,Qp=p*U,p*V
    for z,zp in ((-1,2),(2,-1),(0,1),(1,0)):
        if p:
            P=U*V
            X1,R1=1,-crt(z,U,zp,V);X2,R2=0,P
            lip=[(R+z*X)*pow(z-zp,-1,p)%p for X,R in ((X1,R1),(X2,R2))]
        qs=(p,V) if p else (7,11)
        for q in qs:
            for f in (6,10,15,22,26):
                if gcd(f,Q*Qp)>1: continue
                beta=(zp*f*q+Qp,f*q); gamma=(zp,1)
                assert det(beta,gamma)==Qp and beta[1]%q==0 and beta[1]%(q*q)!=0
                taus=set()
                for j in range(q):
                    D=Qp//q*j
                    if p:
                        t1,t2=[crt(X*D*pow(U,-1,V),V,L*D*pow(U,-1,p),p)
                               for X,L in zip((X1,X2),lip)]
                        u=(F(-(R2*t1-R1*t2),V),F(-(X1*t2-X2*t1),V))
                    else: u=(-Q*pow(Q,-1,Qp)*D,0)
                    assert (u[0]-z*u[1])%Q==0 and (u[0]+D-zp*u[1])%Qp==0
                    tau=F(det(u,gamma),Qp)%1
                    assert tau==F(-D*gamma[1],Qp)%1
                    if tau>F(1,2): tau-=1
                    taus.add(tau%1)
                    L=sub(u,mul(tau,beta))
                    assert all(F(l).denominator==1 for l in L)
                    assert (L[0]-zp*L[1])%Qp==0 and (tau*beta[1])%f==0
                    for n,m,ny,mk in product(range(-2,3),repeat=4):
                        y0=add(mul(n,beta),mul(m,gamma))
                        k0=(z*ny+Q*mk,ny)
                        C0=(F(-5,3),0);Ck0=sub((2,0),C0)
                        y=add(y0,L); k=sub(k0,u); Cy=add(C0,u);Ck=sub(Ck0,u)
                        assert sub(k,Ck)==sub(k0,Ck0)
                        assert sub(y,Cy)==sub(sub(y0,C0),mul(tau,beta))
                        assert sub(add(y,k),(2,0))==add(sub(y,Cy),sub(k,Ck))
                        assert (y[1]-Cy[1])%f==y0[1]%f
                        assert (k[1]+Cy[1])==k0[1]+C0[1]
                        assert (y0[1]%q==0)==(m%q==0)
                        geom+=1
                assert len(taus)==q
                for x in range(-q,q+1):
                    avg=F(sum((x-tau*beta[1])%q!=0 for tau in taus),q)
                    assert int(x%q!=0)-avg==F(1,q)-int(x%q==0)
                    harm+=1
                grid+=1

for N,Qp in ((5005,143),(385,55),(1001,143),(273,39)):
    for f,t,nu,V,q in product((6,10,15,22),range(1,10),(-1,1),(-3,-1,1,3),(5,7,11,13)):
        d=f*t
        if gcd(N,d)>1 or Qp%q: continue
        A0=nu%d;M=N//Qp
        for m0 in range(-10,11):
            r=t*m0-A0*M*pow(N,-1,d)*V
            assert (Qp*r+A0*V)%t==0
            if r==0: assert V and V%t==0
            clock+=1

for C,s,x,y,z in (('.5900',0,'-.0100475','-.0421600','-.006175'),
                     ('.8900',1,'-.0100200','-.0421325','-.0061475')):
    c=F(C)+F('.0650')
    front=F('.1543425')
    assert front-F('.1340')/4+(c+F('.0210')-(4+s)*F('.299890'))/4==F(x)
    assert front-F('.1340')/4+(c+F('.0420')+F('1.350')-(9+s)*F('.299890'))/4==F(y)
    assert front+(c+F('.0420')+F('1.350')-F('.289950')-(8+s)*F('.299890'))/4==F(z)
print(geom,grid,harm,clock)
