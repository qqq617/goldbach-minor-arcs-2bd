#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

pp=(5,7,11,13)
R,S=91,55
A=17
rows=large=back=crt=sharedzero=0
for flags in product((0,1),repeat=4):
    eS=(5 if flags[0] else 1)*(11 if flags[2] else 1)
    eR=(7 if flags[1] else 1)*(13 if flags[3] else 1)
    R0,S0=R//eR,S//eS
    for t,w in product((2,3,4,6,8,9,12,16),range(2,35)):
        if gcd(w,S*eR)>1:
            # At a shared marked right prime the first Kloosterman entry
            # is zero mod p; the true second entry is a unit.
            candidates=[p for p in pp if w%p==0 and (S*eR)%p==0]
            for p in candidates:
                pe=p*p
                assert all((pow(z+p,-1,pe)-pow(z,-1,pe))%pe
                           for z in range(1,p) )
                sharedzero+=1
            continue
        d=gcd(w,t)
        w0,t0=w//d,t//d
        a0=pow(t,-1,R0)
        for nu in range(1,13):
            x=nu+eS*w*a0
            v0=t0*nu+eS*w0
            if gcd(x,R0*w)>1:
                continue
            assert (t0*x-v0)%(R0*w0)==0 and gcd(v0,w0)==1
            c0=R0*w
            for m in (-2,1,3):
                xold=(x*pow(eS,-1,c0))%c0
                n=11*13-5*7
                scale=pow(eR,-1,c0)
                old=F(eR*eS*m*scale*xold+A*n*pow(S,-1,c0)*scale*pow(xold,-1,c0),c0)-F(eR*eS*m*pow(t,-1,R),R)
                new=F(m*(x-eS*w*a0)+A*n*pow(eR*S0*x,-1,c0),c0)
                assert (old-new).denominator==1
                crt+=1
            for off in (0,2):
                p,r=pp[off:off+2]
                gamma=r if flags[off+1] else 1
                bi=p if flags[off] else 1
                b=eS//bi
                rr,Pi=r//gamma,gamma*(p//bi)
                iv=pow(Pi*x,-1,rr*w)
                cnum=A*b*(Pi*v0*iv-t0)
                assert cnum%(rr*w0)==0
                C=cnum//(rr*w0)
                md=d*Pi*v0
                assert F(A*b*iv,rr*w)-F(A*b,nu*rr*Pi*w)==F(C,md)-F(A*b*eS,d*nu*rr*Pi*v0)
                for j in (-2,0,3):
                    eta=C+j*md
                    znum=eta*rr*nu-A*b*eS
                    assert znum%(v0*d)==0
                    z=znum//(v0*d)
                    jnum=eta*rr*w0+A*b*t0
                    assert jnum%v0==0
                    J=jnum//v0
                    assert nu*J-w*z==A*b and J%Pi==0 and (eS*J+t*z)%rr==0
                    for step in (-2,0,1):
                        zp=z+nu*step
                        Jp=J+w*step
                        T=eS*Jp+t*zp
                        yes=Jp%Pi==0 and T%rr==0
                        assert yes==(T%rr==0 and (T//rr-C)%md==0)
                        if Jp==0:
                            assert (A*b)%w==0
                        if T==0:
                            assert (A*b*eS)%(t*nu+eS*w)==0
                        back+=1
                    rows+=1
                    large+=d>1

corners=[]
for U,V,D in product(*[tuple(map(F,r)) for r in [
    ('0.14995','0.15005'),('0.25995','0.26005'),('0.199815','0.20006')]]):
    corners.append(2*D-U-V)
assert max(corners)==F('-.009780')
print(f"{rows} marked digit rows ({large} with saturated d0 > 1), {back} inverse grid cases")
print(f"{crt} root CRT checks, {sharedzero} prime-square vanish checks")
print(f"zero-carrier {float(max(corners)):.6f}; d-tail -0.000800")
