#!/usr/bin/env python3
"""Exact checks for physical-u recombination and the zero-share factors."""
from fractions import Fraction as F
from math import gcd
from itertools import product

def e(x):
    return x % 1

def divs(n):
    return [d for d in range(1,n+1) if n%d==0]

def mob(n):
    sign = 1
    k = 2
    while k*k <= n:
        if not n%k:
            n//=k
            sign=-sign
            if not n%k: return 0
        k+=1
    return -sign if n>1 else sign

def B(n,x):
    return sum((F(mob(n//d)*d,n) for d in divs(n) if x%d==0), F(0))

def crt(values, primes):
    N = 1
    for p in primes: N*=p
    return sum(v*(N//p)*pow(N//p,-1,p) for v,p in zip(values,primes))%N

nf = np = nc = nt = ng = 0
for f in (2,3,6,10,15,30,42,105):
    ps=[p for p in (2,3,5,7) if f%p==0]
    for k in range(-3*f,3*f+1):
        v=F(1)
        for p in ps: v*=1-(F(1,p)) if k%p==0 else -F(1,p)
        assert B(f,k)==v==B(f,-k)
        nf+=1
    for U in range(-2*f,2*f+1):
        f0=gcd(U,f); eta=f//f0
        for h in range(f):
            assert B(f,h+U)==B(f0,h)*B(eta,h+U)
            if eta>1:
                assert gcd(U,eta)==1
                assert sum((B(eta,h+j*U) for j in range(eta)),F(0))==0
            np+=1

for Q,Qp,ps,pps in ((5,7,(5,),(7,)),(15,77,(3,5),(7,11)),(55,21,(5,11),(3,7))):
    N=Q*Qp
    for ang in ((2,-1),(-2,3),(0,1),(3,-2)):
        z=crt([ang[0]+i for i in range(len(ps))]+[ang[1]-i for i in range(len(pps))],ps+pps)
        for a,b,c,d in ((1,0,0,1),(1,1,0,1),(0,1,-1,0),(2,1,1,1)):
            X1,R1=a,a*(-z)+b*N
            X2,R2=c,c*(-z)+d*N
            assert X1*R2-X2*R1==N
            for h,u,hp,up in product(range(-2,3),repeat=4):
                wy=(z*u+Qp*h,u); wk=(z*up+Q*hp,up)
                w=(wy[0]+wk[0],wy[1]+wk[1])
                y1=(X1*wy[0]+R1*wy[1]); y2=(X2*wy[0]+R2*wy[1])
                assert y1%Qp==y2%Qp==0
                y1//=Qp; y2//=Qp
                D1=X1*w[0]+R1*w[1]; D2=X2*w[0]+R2*w[1]
                inv=pow(Qp,-1,Q)
                assert (D1*inv-y1)%Q==(D2*inv-y2)%Q==0
                assert (R2*y1-R1*y2)%Q==(X1*y2-X2*y1)%Q==0
                assert ((R2*y1-R1*y2)//Q,(X1*y2-X2*y1)//Q)==wy
                nc+=1
                for f,b1,b2,o1,o2,theta in (
                    (6,1,5,1,-2,F(7,6)),(10,3,7,-3,4,-F(8,7)),(15,1,14,0,3,F(11,4))):
                    C_y=(theta,0); C_k=(3-theta,0)
                    g1=F(b1,f)+F(o1,Q); g2=F(b2,f)+F(o2,Qp)
                    v=w[1]; xu=-(wy[1]-C_y[1])
                    assert e((g1+g2)*xu+g1*v)==e(g1*wk[1]-g2*wy[1])
                    assert e(F(o1,Q)*(xu+v)+F(o2,Qp)*xu)==e(F(o1,Q)*wk[1]-F(o2,Qp)*wy[1])
                    assert (gcd(wy[1],Qp)==1 and gcd(wk[1],Q)==1)==(gcd(-xu,Qp)==1 and gcd(xu+v,Q)==1)
                    assert C_y[0]+C_k[0]==3
                    nt+=1

for f in (6,10,15,30,42,105):
    for G in range(1,61):
        for W in (20,50,101,203):
            M=f*G//gcd(f,G)
            true=sum(1 for d in range(W,2*W+1) if d%f==0 and d%G==0)
            assert true==2*W//M-(W-1)//M
            if true: assert true<=3*F(W,M)
            ng+=1
raw=F('.3400')+F('.5900')-F('1.311965')
raw_one=F('.1700')+F('.5900')+F('.1720')+F('.0075')-F('1.311965')
assert F('.749815')-F('.1720') < F('.5780')
assert F('.599280')-F('.1720') < F('.4280')
front=F('.0873425')
assert front+raw/4==F('-.00814875')
assert front+raw_one/4==F('-.00577375')
print(nf,np,nc,nt,ng, float(front+raw/4), float(front+raw_one/4))
