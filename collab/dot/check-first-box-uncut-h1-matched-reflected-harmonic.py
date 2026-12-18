#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

def inv(x,q):
    return pow(x,-1,q) if q>1 else 0

def crt(pairs):
    a,M=0,1
    for b,m in pairs:
        a+=M*((b-a)*inv(M,m)%m)
        M*=m
    return a

rng=Random(121815)
grid=zero=hole_obstruction=weber=0
for p,r,pp,rp in ((5,7,11,13),(7,11,13,17)):
    q,qp=p*r,pp*rp
    Q=q*qp
    assert F(q,q)*Q*F(1,p)*F(1,r)*F(1,pp)*F(1,rp)==1
    for d in (1,2,3,4,6,9):
        assert gcd(d,Q)==1
        for hp,hr in ((1,0),(0,1),(1,1)):
            for _ in range(160):
                H1=rng.randrange(-100,101)
                if gcd(H1,q)>1:continue
                bp=H1*inv(q//p,p)%p
                br=H1*inv(q//r,r)%r
                cp=0 if hp else rng.randrange(pp)
                cr=0 if hr else rng.randrange(rp)
                de=rng.randrange(d)
                tau=F(bp,p)+F(br,r)+F(cp,pp)+F(cr,rp)+F(de,d)
                n=Q*(rng.randrange(-4,5)-tau)
                h2ref=(qp*H1+n)/q
                assert (d*n).denominator==(d*h2ref).denominator==1
                assert (not hp or int(d*h2ref)%pp==0)
                assert (not hr or int(d*h2ref)%rp==0)
                assert ((d*(qp*H1+n-Q*F(1,p))/q).denominator>1)
                hole_obstruction+=1
                grid+=1

    A=216
    # Left inverse sign gives +sigma x/(t R), hence the extra chirp.
    R=r*rp
    for t,sgn in product((1,2,4,6),(-1,1)):
        for _ in range(250):
            eta=rng.randrange(3,140)
            z=rng.randrange(-30,40)
            K=sgn*eta+t*z
            if K<=0 or gcd(eta,A*t*R*K)>1 or gcd(K,p*pp)>1:continue
            W0=A*t*inv(eta,K)%K
            C0=(eta*W0-A*t)//K
            lam_p=-W0*inv(K,p)%p
            lam_r=-C0*inv(eta,r)%r
            lam=crt([(lam_p,p),(lam_r,r)])
            for h in (1,2,3,9):
                if gcd(h,q)>1:continue
                H1=-h
                n=qp*h
                bp=H1*inv(q//p,p)%p
                br=H1*inv(q//r,r)%r
                phase=F(h*W0,q*K)-F(bp*lam_p,p)-F(br*lam_r,r)
                regenerated=F(A*t*h*inv(p*eta,r*K),r*K)
                assert (phase-regenerated).denominator==1
                for d in (1,2,3,4,6,9):
                    for de in range(d):
                        freq=F(n,Q)+F(bp,p)+F(br,r)+F(de,d)
                        assert (freq.denominator==1)==(de==0)
                        zero+=1
            j=Q
            C=C0+j*eta
            W=W0+j*K
            assert C and W and eta*W-C*K==A*t
            x,n=F(5,7),F(9,11)
            lam1=F(W,C*t)
            lam2=F(eta,C)-F(A,C*C)/lam1
            assert lam2==F(K,W)
            lhs=F(x,t*t*R)/lam1 + F(A*x,R*W*W)/lam2 + F(n,Q)/lam2 + F(sgn*x,t*R)
            rhs=F(2*sgn*x,t*R)-F(sgn*x*z,R*K)+F(n*W,Q*K)
            assert lhs==rhs
            weber+=1
assert min(grid,zero,hole_obstruction,weber)>0
print(f"{grid} exact two-clock grids; {hole_obstruction} physical-hole counter-frequencies")
print(f"{zero} zero reflected rows and divisor modes; {weber} signed two-Weber rational phase checks")
