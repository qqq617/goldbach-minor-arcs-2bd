#!/usr/bin/env python3
"""Exact mixed cusp recurrence, four arithmetic IE arms, and power caps."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                     for j in range(2)) for i in range(2))
def n(t): return ((1,t),(0,1))
def bn(t): return ((1,0),(t,1))
def a(t): return ((t,0),(0,1))
def invmat(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def crt(x,m,y,n):
    assert gcd(m,n)==1
    return x+(y-x)*pow(m,-1,n)%n*m
def inv(x,n):return pow(x,-1,n)
A=103
nM=nP=0
for p,r,t1,t2 in ((5,7,11,13),(7,11,5,13),(11,5,13,7)):
    for k in (-3,-2,1,2,3):
        for a0 in range(1,abs(k)+1):
            if k%a0: continue
            M=t1*a0;R0=r*t2;q0=R0*M;Q=p*p*R0; C=r*p
            t=q0*inv(q0,p)
            for sg in (-1,1):
                ck=-sg*k*t2 # standard finite additive component
                U=mm(mm(mm(n(t),bn(-t)),n(t)),n(t*ck))
                al,be=U[0];ga,de=U[1]
                L=mm(a(F(1,p)),mm(U,a(p)))
                for d0 in range(1,4):
                    NN=M*d0
                    if gcd(NN,p*R0)!=1:continue
                    for DD in range(1,NN):
                        if gcd(DD,NN)!=1:continue
                        AA=crt(inv(p*R0*DD,NN),NN,-ck*inv(R0*NN,p),p)
                        BB=(p*R0*AA*DD-1)//NN
                        assert p*R0*AA*DD-BB*NN==1
                        c1=p*(al*NN+ga*p*DD)
                        d1=be*NN+de*p*DD
                        a1=al*AA+(ga//R0)*BB
                        b1=(R0*be*AA+de*BB)//p
                        assert p*b1==R0*be*AA+de*BB and c1%(p*p*M)==0
                        assert R0*a1*d1-b1*c1==1
                        # Multiply by sqrt(R0) on both sides of the real matrix identity.
                        assert mm(((R0*a1,b1),(R0*c1,R0*d1)),invmat(L))==(
                                    (R0*AA,F(BB,p)),(p*R0*NN,p*R0*DD))
                        for xi in (1,2,p+1):
                            assert (-A*abs(xi)*ck*inv(R0*NN*NN,p)-A*sg*xi*k*inv(r*NN*NN,p))%p==0
                        nM+=1
                    for x in range(1,NN):
                        if gcd(x,NN)!=1:continue
                        for z in range(-p,p+1):
                            if gcd(z,C)!=1:continue
                            for u,v in product((0,1),repeat=2):
                                jn=C*A*inv(Q*x,NN)%NN
                                jr=NN*inv(z,r)%r
                                j=crt(jn,NN,jr,r)
                                if u==0:
                                    jp=(NN*inv(z,p)+A*k*inv(NN,p))%p
                                    j=crt(j,NN*r,jp,p)
                                    assert ((j*NN-A*k)*z-NN*NN)%p==0
                                    assert j*z!=NN
                                ell=crt(t2*p**v*x%NN,NN,-NN*inv(k*p**(1-v),t2),t2)
                                assert j%r and ell%t2
                                assert (p**(1-v)*j*ell-A)%NN==0
                                carrier=NN+k*p**(1-v)*ell
                                assert carrier%t2==0
                                assert carrier!=0
                                if p**(1-v)*j*ell==A: assert v==1
                                nP+=1
S=tuple(map(F,(".147645",".147655")))
G=tuple(map(F,(".027200",".028250")))
assert max(F(1,2)+(5*s+g)/2-2*s for s,g in product(S,G))==F(".5879525")
assert min((1-3*s)/2 for s in S)>F(".27")
assert min((1-g)/2-s for s,g in product(S,G))>F(".33")
assert max(g-s for s,g in product(S,G))==F("-.119395")
print("mixed cusp cases",nM,"four IE CRT cases",nP,"maximum",F("-.119395"))
