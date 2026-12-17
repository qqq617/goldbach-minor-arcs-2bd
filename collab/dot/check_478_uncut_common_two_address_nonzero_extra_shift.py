from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

rng=Random(478812)
r,s,t1,t2=17,19,23,29
P,L=r*s,r*s*t1*t2
count=neg=common=div_arm=0
for _ in range(62000):
    k=rng.choice((-12,-10,-8,-6,-4,-3,-2,-1,1,2,3,4,6,8,10,12))
    J=rng.randint(-120,120)
    kap=rng.choice([z for z in range(-23,24) if z])
    Jp=J+k*kap
    if not J*Jp or gcd(J,r)>1 or gcd(Jp,s)>1: continue
    g=gcd(J,Jp); e=gcd(g,kap); c=g//e
    if c==1:continue
    k0=k//c; ke=kap//e
    J1,J1p=J//g,Jp//g
    assert J1p-J1==k0*ke and gcd(J1,k0)==1 and gcd(ke,c)==1 and gcd(J1,J1p)==1
    W=t1*rng.choice([z for z in range(-100,101) if z])
    Wp=t2*rng.choice([z for z in range(-100,101) if z])
    if (Wp-W)%k:continue
    h2=(Wp-W)//k
    Ab=h2*J-kap*W
    if Ab<=0 or gcd(Ab,L)>1:continue
    delta,b=rng.choice((1,2,3,4,6)),rng.choice((1,2,3,4,6))
    DD=delta*g
    be=(pow(P,-1,DD)+DD//2)%DD-DD//2
    la=(1-P*be)//DD
    assert be and (1-P*be)%DD==0
    Gcd=gcd(h2,W)
    d=rng.choice([j for j in range(1,min(Gcd,80)+1) if Gcd%j==0])
    assert Ab%(d*e)==0
    Ae=Ab//(d*e)
    K0=k0*Ae
    f,fp=W//(d*t1),Wp//(d*t2)
    assert (ke*t1*f+Ae)%(c*J1)==0
    assert t2*J1*fp-t1*J1p*f==K0
    den=t2*abs(J1)
    fa=-K0*pow(t1*J1p,-1,den)%den
    assert (f-fa)%den==0
    for h in (-16,-12,-6,-3,-2,-1,1,2,3,6,12,16):
        if d*h*b%DD:continue
        h1=d*h*b//DD
        ell=c*h1*t1*t2*be
        assert ell!=0 and delta*e*ell-d*t1*t2*h*b*be==0
        assert F(ell*f,t2*c*J1)-F((ell//c)*fa,t2*J1)==int(F(ell*f,t2*c*J1)-F((ell//c)*fa,t2*J1))
        z1=F(-h*b*la*(k*Ab//g)*pow(r*J1p,-1,abs(s*J1)),s*J1)
        z2=F((ell//c)*fa,t2*J1)
        z3=F(-K0*h1*pow(r*J1p,-1,abs(s*J1)),s*J1)
        assert (z1+z2-z3).denominator==1
        assert F(d*t1*h*b,delta*J)*(be-F(1,P))-F(ell,t2*c*J1)==-F(d*t1*h*b,delta*J*P)
        count+=1
        neg+=int(J<0 or h<0 or ell<0)
        common+=int(gcd(Ab,k)>1)
        div_arm+=int(d>1)

# Exact removal of the kappa_e/c_k unit mask:
ie=0
for c,k0,a,b in product(range(2,15),range(1,8),range(-8,9),range(-8,9)):
    if (b-a)%k0: continue
    ke=(b-a)//k0
    ps=[p for p in (2,3,5,7,11,13) if c%p==0]
    ds={1:1}
    for p in ps: ds.update({z*p:-sgn for z,sgn in list(ds.items())})
    assert int(gcd(ke,c)==1)==sum(sgn for z,sgn in ds.items() if (b-a)%(k0*z)==0)
    ie+=1

assert count>500 and common>100 and div_arm>50
assert F(-153529,64)+1492==F(-58041,64)
print(count,neg,common,div_arm,ie)
