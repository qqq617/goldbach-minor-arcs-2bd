#!/usr/bin/env python3
from fractions import Fraction
from itertools import product

inv=lambda a,m:pow(a,-1,m)
u,r,rp=7,11,13
c=u*r*rp
phase=gate=0
for z,x,xp in product(range(1,u),range(1-r,0),range(1-rp,0)):
    P=(z*(c//u)*inv(c//u,u)+x*(c//r)*inv(c//r,r)
       +xp*(c//rp)*inv(c//rp,rp))%c
    sel=(z-x-xp)%u==0
    for nu in (-17,-1,0,1,15,77):
        orig=(Fraction(nu*z*inv(r*rp,u),u)+Fraction(nu*x*inv(u*rp,r),r)
              +Fraction(nu*xp*inv(u*r,rp),rp))
        rec=(Fraction(nu*z*inv(r*rp,u),u)-Fraction(nu*x*inv(r,u*rp),u*rp)
             -Fraction(nu*xp*inv(rp,u*r),u*r)+Fraction(nu*(x+xp),c))
        assert (orig-rec)%1==0 and (orig-Fraction(nu*P,c))%1==0
        assert sel==((z-x-xp)%u==0)
        phase+=1
    if not sel:
        continue
    for e in (1,u,r,rp,u*r,u*rp,r*rp,c):
        for p in range(9,50):
            native=(p-P)%(c//e)==0
            flags=((e%u==0 or p%u==z) and
                   (e%r==0 or (p-x)%r==0) and
                   (e%rp==0 or (p-xp)%rp==0))
            assert native==flags
            if e==1 and native:
                a,ap=(p-x)//r,(p-xp)//rp
                assert a>=1 and ap>=1 and (p-a*r-ap*rp)%u==0
            if e==r and native:
                ap=(p-xp)//rp
                assert ap>=1 and (x-ap*rp)%u==0
            if e==rp and native:
                a=(p-x)//r
                assert a>=1 and (xp-a*r)%u==0
            if e==r*rp:
                assert native==((p-x-xp)%u==0)
            gate+=1

translated=0
for h in range(u):
    for x,xp in product(range(1-r,0),range(1-rp,0)):
        z=(x+xp+h)%u
        if not z:
            continue
        for p in range(9,50):
            a=(p-x)//r if (p-x)%r==0 else None
            ap=(p-xp)//rp if (p-xp)%rp==0 else None
            for e in (1,u,r,rp,u*r,u*rp,r*rp,c):
                native=((e%u==0 or p%u==z) and
                        (e%r==0 or a is not None) and
                        (e%rp==0 or ap is not None))
                if native and e==1:
                    assert (p-a*r-ap*rp+h)%u==0
                if native and e==r:
                    assert (x-ap*rp+h)%u==0
                if native and e==rp:
                    assert (xp-a*r+h)%u==0
                if e==r*rp:
                    assert native==((p-x-xp-h)%u==0)
                translated+=1

sigma,q=Fraction(".300185"),Fraction(".5625")
assert sigma+3*q-2==Fraction("-.012315")
assert sigma+3*q-2+Fraction(".012")==-Fraction(".000315")
print(f"{phase} restored-real chirps; {gate} zero and {translated} translated re-Poisson gates; exact corners")
