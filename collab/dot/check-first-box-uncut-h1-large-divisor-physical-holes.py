#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

def crt(pairs):
    x, mod = 0,1
    for a,v in pairs:
        x+=mod*((a-x)*pow(mod,-1,v)%v)
        mod*=v
    return x

rng=Random(121814)
rows=zero_both=literal_h1_break=0
for p,r,pp,rp in ((7,11,13,17),(5,7,11,13)):
    A=2**3*3**2
    Q=p*r*pp*rp
    for t,sgn in product((1,2,3,4),(-1,1)):
        for _ in range(70):
            eta=rng.randrange(3,150)
            z=rng.randrange(-38,39)
            K=sgn*eta+t*z
            if K<=0 or gcd(eta,A*t*r*rp*K)>1 or gcd(K,p*pp)>1:continue
            W0=A*t*pow(eta,-1,K)%K
            C0=(eta*W0-A*t)//K
            for hp,hr in product((0,1),repeat=2):
                j=crt([
                    (-W0*pow(K,-1,pp),pp),
                    (-C0*pow(eta,-1,rp),rp),
                    ((1-hp-W0)*pow(K,-1,p),p),
                    ((1-hr-C0)*pow(eta,-1,r),r)])
                j+=Q
                W=W0+K*j
                C=C0+eta*j
                assert W and C and C%rp==W%pp==0 and eta*W-C*K==A*t
                assert (W-sgn*C)%t==0 and (W%p==0)==bool(hp) and (C%r==0)==bool(hr)
                M0=crt([(W*pow(K,-1,p),p),(C*pow(eta,-1,r),r)])
                for M in (M0-p*r,M0,M0+p*r):
                    V=M*eta-C
                    Z=M*K-W
                    assert V%r==Z%p==0 and V*K-eta*Z==A*t and V and Z
                    if hp: assert M%p==0
                    if hr: assert M%r==0
                    if M==0:
                        assert hp and hr and V==-C and Z==-W
                        zero_both+=1
                    rows+=1
    # A true shared-h determinant can obey only the t0 congruence.
    t=4; C=2*rp; h=gcd(C,t)
    t0=t//h
    for xi in range(1,700):
        W=h*pp*xi
        for eta in range(1,2*pp):
            if gcd(eta,A*t)>1 or (W-C)%t or (eta*W-A*t)%C:continue
            K=(eta*W-A*t)//C
            assert (K-eta)%t0==0
            literal_h1_break+=(K-eta)%t!=0
assert min(rows,zero_both,literal_h1_break)>0

checks=0
for scale,a,b in product((7,9,18,100),range(1,8),range(1,14)):
    f=F(scale)
    t=F(a,8)*f
    gamma=F(b,5*t)
    base=(t*t/f)**2*gamma*t/f
    assert base*min(1,1/(t*gamma))**2<=f
    checks+=1

corn=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y
    B=p+e0-D
    f=N-B
    H=2*D-(1-N-B)
    corn.append((f/2-F('.025'),F('.025')+H-D,4*D+f-1,f/2-D))
m=list(map(max,zip(*corn)))
assert m==[F('-.001120'),F('-.002400'),F('-.152000'),F('-.1760575')],m
print(f"{rows} exact signed hole/mark cases, {zero_both} literal M=0 intersections, {literal_h1_break} genuine h>1 weaker congruences")
print(f"{checks} two-count squared inequalities, {len(corn)} exact frame corners: {[float(x) for x in m]}")
