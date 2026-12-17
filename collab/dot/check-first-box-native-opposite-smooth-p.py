#!/usr/bin/env python3
from fractions import Fraction
from math import gcd

inv=lambda x,m: pow(x,-1,m)
ell,u,d,dp=15,71,41,11
g,gp=(u-d)//ell,(u-dp)//ell
assert (g,gp)==(2,4)
A=2
first=wide=0
for r,rp in [(83,89),(83,97),(89,97),(101,107)]:
    for p in (75,77,79,83,97,109,113,127):
        if gcd(p,u*r*rp)!=1:
            continue
        for k in (-8,-5,-1,1,3,5,8):
            t=u%ell
            # Exact original-to-reciprocal identity only on the actual
            # units required there.  p=75 is deliberate extra support.
            for R,D,G in [(r,d,g),(rp,dp,gp)]:
                if gcd(p,ell)==1:
                    native=Fraction(A*k*inv(t*p*R,ell),ell)+Fraction(A*k*inv(ell*R*u,p),p)+Fraction(A*k*inv(ell*p*D,R),R)
                    transformed=Fraction(A*k,u*ell*p*R)+Fraction(-A*k*inv(ell*p*R,u),u)+Fraction(A*k*G*inv(u*D*p,R),R)
                    assert (native-transformed)%1==0
                    first += 1
            c=u*r*rp
            bs=[-A*k*inv(ell,u)*(inv(r,u)-inv(rp,u)),
                A*k*g*inv(u*d,r),
                -A*k*gp*inv(u*dp,rp)]
            theta=sum(b*(c//m) for b,m in zip(bs,(u,r,rp)))%c
            assert [theta*inv(c//m,m)%m for m in (u,r,rp)]==[b%m for b,m in zip(bs,(u,r,rp))]
            assert all(b%m for b,m in zip(bs,(u,r,rp)))
            assert (sum(Fraction(b*inv(p,m),m) for b,m in zip(bs,(u,r,rp)))-Fraction(theta*inv(p,c),c))%1==0
            wide+=1
# Local d AP frequency distinctness and proper bounds.
for r in (83,89,97,101,107):
    values={2*inv(ell,r)*(inv(v,r)-inv(u,r))%r for v in (d,dp)}
    assert len(values)==2 and 0 not in values

z,sigma,q=map(Fraction,(".29005",".300185",".5625"))
assert z+3*q-2==Fraction("-.022450")
assert sigma+3*q-2==Fraction("-.012315")
assert sigma+3*q-2+Fraction(".012")==Fraction("-.000315")
print(f"{first} original reciprocity cases and {wide} three-active smooth-p CRT cases; corners exact")
