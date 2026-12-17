from fractions import Fraction as F
from math import gcd
from random import Random

rng=Random(478824)
r,s,t1,t2=17,19,23,29
P,L=r*s,r*s*t1*t2
count=neg=div_arm=ram=0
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
    if gcd(J1p,c)>1: continue
    assert gcd(ke,c)==1 and J1p-J1==k0*ke and gcd(J1,J1p)==1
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
    Gcd=gcd(h2,W)
    d=rng.choice([j for j in range(1,min(Gcd,80)+1) if Gcd%j==0])
    assert Ab%(d*e)==0
    Ae=Ab//(d*e)
    D=k0*Ae
    f,fp=W//(d*t1),Wp//(d*t2)
    assert t2*J1*fp-t1*J1p*f==D
    den=t2*abs(J1)
    fa=-D*pow(t1*J1p,-1,den)%den
    assert (f-fa)%den==0
    ga=pow(ke*t1*t2,-1,c)
    lg=(1-ga*ke*t1*t2)//c
    for h in (-16,-12,-6,-3,-2,-1,1,2,3,6,12,16):
        if d*h*b%(delta*e):continue
        h0=d*h*b//(delta*e)
        ell=h0*t1*t2*be
        if ell%c==0:continue
        assert delta*e*ell-d*t1*t2*h*b*be==0
        z1=F(-h*b*la*(k*Ab//g)*pow(r*J1p,-1,abs(s*J1)),s*J1)
        z2=F(ell*f,t2*c*J1)
        lift=F(ell*lg*fa,t2*J1)-F(ell*ga*Ae,c*J1)
        assert (z2-lift).denominator==1
        z3=F(-D*h0*pow(r*J1p,-1,abs(s*c*J1)),s*c*J1)
        extra=F(-h0*Ae*pow(r*s*ke*J1p,-1,c),c)
        assert (z1+z2-z3-extra).denominator==1
        assert F(d*t1*h*b,delta*J)*(be-F(1,P))-F(ell,t2*c*J1)==-F(d*t1*h*b,delta*J*P)
        assert D*h0*delta**2*g**2==h*k*(Ab*delta*b)*c
        count+=1
        neg+=int(J<0 or h<0 or ell<0)
        div_arm+=int(d>1)
        ram+=int(gcd(J1,c)>1)

assert count>400 and div_arm>50 and ram>50
assert F(-58041,64)+700==F(-13241,64)
print(count,neg,div_arm,ram,F(-13241,64))
