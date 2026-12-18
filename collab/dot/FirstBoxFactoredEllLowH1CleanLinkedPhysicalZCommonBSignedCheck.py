from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from random import Random

def inv(a,m):
    return pow(a,-1,abs(m)) if abs(m)>1 else 0

def fr(x):
    return x%1

rng=Random(135022)
C=dict(z_fusion=0, jac=0, rec=0, offphase=0, nonunit_period=0, angle_carrier=0, origin=0, diagonal=0, pooled_residue=0)

for d,p0,p1,p2 in ((7,11,13,17),(11,19,17,23),(13,23,29,31)):
    PA=p1*p2
    P=p0*PA
    for g0,g1,g2,bd,w,da1,da2 in product((1,p0),(1,p1),(1,p2),
            (-667,-19,-2,1,13,351),(-259,1,37,141,691),(-3,-1,0,2),(-2,0,1,3)):
        if w%d==0:
            continue
        g=g1*g2
        PP=PA//g
        dz=g0*g
        # Exact e lock and Fourier Jacobian with E set to 1.
        eps=-F(bd*P,PP*dz)
        jac=F(P,dz)
        assert eps==-F(bd*p0,g0) and jac==F(P,g0*g)
        C["jac"]+=1
        if not da1 or not da2:
            # This is the exact artificial reinstatement after additive-centering,
            # not an extra attempt to invert a zero angle.
            assert g0*w-d*bd*da2 != 0
            C["angle_carrier"]+=1
            continue
        if gcd(da1,p1)!=1 or gcd(da2,p2)!=1:
            continue
        for p,a in ((p1,da1),(p2,da2)):
            if PP%p==0:
                left=(bd-g0*w*inv(d*a,p))%p==0
                right=(g0*w-d*bd*a)%p==0
                assert left==right
        C["z_fusion"]+=1
    for w,bd,da1,da2,g0 in product(range(-10,11),(-24,-13,-1,1,7,61),
                                    (-2,0,1,3),(-4,-1,0,2),(1,p0)):
        if w%d==0:
            continue
        I1=int((g0*w-d*bd*da1)%p1==0)
        I2=int((g0*w-d*bd*da2)%p2==0)
        assert I1*I2-F(I2,p1)-F(I1,p2)+F(1,PA)==(I1-F(1,p1))*(I2-F(1,p2))
        C["origin"]+=1

for d,p0,a,A,nu,q in product((7,11,13),(17,19),(3,5,9),(2,3,5),(-6,-1,1,4),(23,29)):
    if gcd(a*A*p0*q,d)!=1 or not 0<abs(nu)<d:
        continue
    for g0 in (1,p0):
        C0=A*inv(a*p0,d)
        vs=(C0*nu*inv(q,d))%d
        w=g0*q*vs
        assert w%d!=0
        target=A*nu*inv(a*(p0//g0),d)
        assert w%d==target%d
        C["pooled_residue"]+=1

for _ in range(80000):
    d=rng.choice((7,11,13,17))
    p=rng.choice((23,29,31,37))
    bd=rng.choice(tuple(range(-100,0))+tuple(range(1,101)))
    n=rng.randrange(-130,150)
    w0=rng.randrange(1,d)
    k=rng.choice((-8,-3,-2,-1,1,2,5,9))
    if not gcd(p,bd)==1:
        pp=abs(bd)//p
        assert fr(F(p*k*inv(101,abs(bd)),bd)*pp)==0
        C["nonunit_period"]+=1
        continue
    lhs=F(k*(n+w0*inv(d,p))*inv(bd,p),p)
    rhs=-F(k*n*inv(p,bd),bd)-F(k*w0*inv(p,d*bd),d*bd)+F(k*(d*n+w0),d*bd*p)
    assert fr(lhs-rhs)==0
    C["rec"]+=1

for d,p,pp in product((5,7,11,13), (17,19,23,29), (17,19,23,29)):
    for k,kp in product((-7,-4,-1,1,3,5),repeat=2):
        dest=k*pp-kp*p
        for bd in (-313,-103,-23,-13,-11,-5,-2,-1,1,2,5,7,11,13,23,103,313):
            if gcd(bd,p*pp)!=1 or dest%bd:
                continue
            if abs(bd)>max(abs(k),abs(kp))*(p+pp):
                assert dest==0 and (p,k)==(pp,kp)
                C["diagonal"]+=1
            if p!=pp:
                assert dest and gcd(dest//bd,p*pp)==1
            for w0 in range(1,d):
                left=F(-w0*(k*inv(p,d*bd)-kp*inv(pp,d*bd)),d*bd)
                right=F(-w0*(dest//bd)*inv(p*pp,d),d)
                assert fr(left-right)==0
                C["offphase"]+=1

def ft(*xs): return tuple(map(F,xs))
corners=[]
for S,N,PS,B,b,g,H,J in product(
  ft(".29989",".300185"),ft(".28995",".29005"),ft(".5624",".5625"),
  ft(".2899",".2903"),ft("0",".0054"),ft("0",".00275"),ft("0",".0085"),
  ft(".0220")):
    for K in (S/2,N+PS+S-1):
        L=S-K
        U=b+2*S-B
        X=K+U-H
        E=H+3*S-U
        Z=3*S-E
        yr=3*S-X
        R=S-b-2*g-B+(L-H)/2
        assert yr-(E-S)==L
        assert K+yr-(E-S)-S==0
        assert E-S<S
        assert E>K+S
        vals=(R+(2*H+S-2*U)/2,
              R+(3*(H-U)/2)/2,
              R+(2*K-X-J)/2,
              R+(2*S-X-Z-L)/2,
              R+(-Z-L)/2)
        corners.append(vals)
mx=tuple(max(x) for x in zip(*corners))
assert mx[:4]==ft("-.07072250","-.14532250","-.00585750","-.07072250")
assert mx[4]<mx[0]
print(C)
print("corners",len(corners), *(f"{float(x):.8f}" for x in mx))
