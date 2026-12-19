#!/usr/bin/env python3
"""Exact kappa centers, determinant phase, finite first coordinate and folding."""
from itertools import product
from fractions import Fraction as F
from math import gcd
def divs(n):return [k for k in range(1,n+1) if n%k==0]
def main():
    q=13*17
    P=19*23
    M=q*P
    ns=nv=nf=nr=0
    for d in (4,6,8,9,12,18):
        for kappa in divs(d):
            d1=d//kappa
            for p,z,delta in product((19,23),range(-5,6),[-3,-1,1,4]):
                u0=(-q*z*pow(d*kappa*delta,-1,p))%p
                assert u0*pow(d1,-1,p)%p==(-q*z*pow(d*d*delta,-1,p))%p;ns+=1
            for eta,b,k1,k2,j in product(divs(d),(-3,-1,1,4),(-3,2),(-2,5),(-4,0,3)):
                B=eta*b
                assert gcd(M,d*abs(B))==1
                mod=abs(d*B)
                U=(k1*pow(19,-1,mod)+k2*pow(23,-1,mod))%mod
                rho=kappa*B*j+q*U
                N0=k1*23+k2*19
                N=rho*P-q*N0
                assert N%(kappa*B)==0
                D=N//(kappa*B)
                assert (P*j-D)%d1==0
                X=F(5,3);Y=kappa*P/X
                xi=F(q, kappa*B)*(F(N0,P)-U)
                assert Y*(xi-j)==-kappa*D/X;nv+=1
            for eta,w,a,c,b,t in product(divs(d),[0,1,7],[-12,5],[-3,2],[-2,3],[-7,4]):
                x=(d*eta*b)%M;z=(d1*t+w)%M
                v=(-c*pow(d1,-1,M))%M;u=(a*pow(d*eta,-1,M))%M
                assert (-a*b-c*t-v*z+u*x-c*w*pow(d1,-1,M))%M==0
                assert (d*eta*v+kappa*eta*c)%M==0 and (d*eta*u-a)%M==0
                zz=F(c*w*pow(d1,-1,M),M)-F(c*w,d1*M)+F(c*w*pow(M,-1,d1),d1)
                assert zz.denominator==1;nf+=1
                R=abs(kappa*eta*b)
                if R:
                    A=R*3
                    clocks={(d1*tt+w)*A%(d*eta*abs(b)) for tt in range(R)}
                    assert len(clocks)==1;nr+=1
    print("center CRT, original rho divisions, affine phase, full clocks",ns,nv,nf,nr)
if __name__=='__main__':main()
