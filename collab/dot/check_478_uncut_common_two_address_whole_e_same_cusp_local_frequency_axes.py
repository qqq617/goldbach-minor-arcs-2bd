#!/usr/bin/env python3
"""Literal negative reduced phases/prime readback and marked axis corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm

r,s,t1,t2=5,7,11,13
D,P=r*t1,s*t2
B,C=t1*t2,r*s
L=D*P
cases=0
for u,A,yy in product((1,2,3,4),(1,2,17,-19),(1,2,3,4,7,13,-1)):
    for p,arm,bextra in [(t1,"one",1),(t2,"one",1),(r,"h0",1),
                         (r,"h0",t1),(r,"h0",t2),(t1,"ell0",1)]:
        q=L*u
        c0=q//p
        if gcd(yy,c0)>1:
            continue
        for m,z,h,l in [(1,2,-3,4),(0,1,2,0),(-3,2,1,-1)]:
            n=D*z+P*m
            if D%p==0:
                dm=(D//p)*u
                dz=P*u
                hm=yy*pow(p,-1,dm)%dm+dm
                hz=yy%dz+dz
                H,Hp=p*hm,hz
                assert H%p==0 and H!=0
            else:
                dm=D*u
                dz=(P//p)*u
                hm=yy%dm+dm
                hz=yy*pow(p,-1,dz)%dz+dz
                H,Hp=hm,p*hz
                assert Hp%p==0 and Hp!=0
            assert lcm(dm,dz)==c0 and (Hp-H)%u==0
            k=(Hp-H)//u
            assert F(hm*m,dm)+F(hz*z,dz)==F(H*n,q)+F(k*z,P)
            rhs=A*pow(yy,-1,c0)
            if arm=="one":
                theta=B*h+C*p*l
                dh,dl=C*u,(B//p)*u
                J,Jp=rhs%dh+dh,rhs%dl+dl
                assert (Jp-J)%u==0 and lcm(dh,dl)==c0
                j=(Jp-J)//u
                assert F(J*h,dh)+F(Jp*l,dl)==F(Jp*theta,q)-F(j*h,C)
                tests=[(r,H,J),(s,Hp,J),(t1,H,Jp),(t2,Hp,Jp)]
                jacobian_ratio=F(1,p)
            elif arm=="h0":
                theta=C*bextra*l
                dl=(B//bextra)*u
                Jp=rhs%dl+dl
                assert F(Jp*l,dl)==F(Jp*theta,q)
                tests=[(t1,H,Jp),(t2,Hp,Jp)]
                jacobian_ratio=F(1,C*bextra)  # j transverse factor absent
            else:
                theta=B*h
                dh=C*u
                J=rhs%dh+dh
                assert F(J*h,dh)==F(J*theta,q)
                tests=[(r,H,J),(s,Hp,J)]
                jacobian_ratio=F(1,B)
            assert jacobian_ratio>0
            for pp,a,b in tests:
                if pp not in (p,bextra):
                    assert (a*b-A)%(pp*u)==0
            assert theta%p==0
            # The positive Ramanujan branch cancels both powers of p exactly
            # in the squared arch argument and in the c denominator.
            if n%p==0:
                assert F(A*n*theta,q*q)==F(A*(n//p)*(theta//p),c0*c0)
                assert F(p,q)==F(1,c0)
            cases+=1

pos=[]
neg=[]
for si,g in product((147645,147655),(27200,28250)):
    U=F(1000000-g-si,2)
    for x in (-400000,0,4000):
        y=U-x
        m=max(0,x)
        unmarked=-U-4*si+(2*si-2*g-y)+(2*g+2*si+2*y+2*m)+(x if x<=0 else -x)
        assert unmarked==0
        for mode in ("single","double","intersection"):
            if mode=="single":
                count_change=0
                prefactor_change=-si
            elif mode=="double":
                count_change=-si+si # absent j and one free prime
                prefactor_change=-si
            else:
                count_change=-si+2*si
                prefactor_change=-2*si
            assert unmarked+count_change+prefactor_change==-si
        neg.append(2*1492-si)
        n=F(5*si,2)-500000-F(g,2)+109375+2*m
        pos.append(128*(F(n,2)+1492))
assert max(pos)==-1542624
assert max(neg)==-144661
print(cases,"signed reduced-coordinate checks;",len(pos),"geometry corners;",
      "positive",max(pos),"/128000000; negative",max(neg),"/2000000")
