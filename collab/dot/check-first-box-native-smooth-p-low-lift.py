#!/usr/bin/env python3
from fractions import Fraction
from math import gcd,lcm
inv=lambda x,m: pow(x,-1,m)

identities=0
for ell,u,d,dp in [(15,71,41,11),(15,71,41,41),(15,41,71,11),(15,41,71,71)]:
    g,gp=(u-d)//ell,(u-dp)//ell
    D=lcm(d,dp)
    A=2
    for r,rp in [(83,89),(89,97),(101,107)]:
        if (r-rp)%u==0:
            continue
        c=u*r*rp
        B=g*(D//d)*rp-gp*(D//dp)*r
        assert gcd(A*B,c)==1
        theta=A*B*inv(D,c)%c
        assert theta*inv(r*rp,u)%u==(-A*inv(ell,u)*(inv(r,u)-inv(rp,u)))%u
        assert theta*inv(u*rp,r)%r==A*g*inv(u*d,r)%r
        assert theta*inv(u*r,rp)%rp==-A*gp*inv(u*dp,rp)%rp
        a0=-A*B*inv(c,D)%D
        a=(A*B+c*a0)//D
        assert a*D==A*B+c*a0
        for p in (75,77,97,109,113):
            if gcd(p,c)!=1:
                continue
            b=theta*inv(p,c)%c
            for j in range(-5,6):
                w=b-c*j
                un=D*p*w-A*B
                assert un%c==0
                n=un//c
                assert A*B+c*n and (n-a0)%D==0
                s=(n-a0)//D
                assert p*w==a+c*s
                if d!=dp:
                    assert n%d==-A*g*dp*inv(u*r,d)%d!=0
                    assert n%dp==A*gp*d*inv(u*rp,dp)%dp!=0
                else:
                    assert n%d==-A*g*inv(u,d)*(inv(r,d)-inv(rp,d))%d
                    assert (n%d==0)==((r-rp)%d==0)
                identities+=1

sigma,q=Fraction(".300185"),Fraction(".5625")
assert Fraction(".574")+sigma+2*q-2==Fraction("-.000815")
assert Fraction(".311")+3*q-2==Fraction("-.001500")
print(f"{identities} signed CRT integer lifts, n-zero classes, artificial p gates and exact corners")
