from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

rng=Random(478863)
r,s,t1,t2=61,67,71,73
P,L=r*s,r*s*t1*t2
count=both=neither=neg=div_arm=squared=0

def split(c,Jp):
    a=1
    rem=c
    for p in (2,3,5):
        power=1
        while rem%p==0:
            rem//=p
            power*=p
        if Jp%p==0: a*=power
    assert rem==1
    return a,c//a

for _ in range(8500):
    c=rng.choice((6,10,12,15,18,20,30))
    e=rng.choice((1,2,3))
    g=e*c
    k0=rng.choice((-2,-1,1,2))
    k=c*k0
    ke=rng.choice([n for n in range(-20,21) if gcd(n,c)==1])
    J1=rng.randint(-80,80)
    J1p=J1+k0*ke
    if not J1*J1p or gcd(J1,J1p)>1: continue
    J,Jp=g*J1,g*J1p
    if J%r==0 or Jp%s==0 or J%t1==0 or Jp%t2==0:continue
    W=t1*rng.choice([z for z in range(-120,121) if z])
    fp=(W*pow(t2,-1,abs(k)))%abs(k)+abs(k)*rng.choice((-3,-2,-1,1,2,3))
    Wp=t2*fp
    if not Wp:continue
    h2=(Wp-W)//k
    kap=e*ke
    assert (Wp-W)%k==0 and Jp-J==k*kap and gcd(J,Jp)==g and gcd(g,kap)==e
    Ab=h2*J-kap*W
    if Ab<=0 or gcd(Ab,L)>1:continue
    de,B=rng.choice((1,2,3,4,6)),rng.choice((1,2,3,4,6))
    DD=de*g
    be=(pow(P,-1,DD)+DD//2)%DD-DD//2
    la=(1-P*be)//DD
    assert be and (1-P*be)%DD==0
    Gcd=gcd(h2,W)
    d=rng.choice([j for j in range(1,min(Gcd,64)+1) if Gcd%j==0])
    assert Ab%(d*e)==0
    Ae=Ab//(d*e)
    D=k0*Ae
    f,fp=W//(d*t1),Wp//(d*t2)
    assert t2*J1*fp-t1*J1p*f==D
    a,b=split(c,J1p)
    assert gcd(a,b)==gcd(a,J1)==gcd(b,J1p)==1
    X=0 if c==1 else next(x for x in range(c) if (x-J1)%a==0 and (x-J1p)%b==0)
    assert gcd(X,c)==1 and gcd(a*r*J1p,s*b*J1)==1
    for h in (-48,-36,-24,-18,-12,-6,-3,3,6,12,18,24,36,48):
        if d*h*B%(de*e):continue
        h0=d*h*B//(de*e)
        ell=h0*t1*t2*be
        if ell%c==0:continue
        assert de*e*ell-d*t1*t2*h*B*be==0
        z1=F(-d*h*B*la*D*pow(r*J1p,-1,abs(s*J1)),s*J1)
        z2=F(ell*f,t2*c*J1)
        z3=F(-D*h0*pow(a*r*J1p,-1,abs(s*b*J1)),s*b*J1)
        little=F(-h0*Ae*pow(r*s*ke*X,-1,c),c)
        assert (z1+z2-z3-little).denominator==1
        if a>1 and b>1:
            assert (little-F(-h0*Ae*pow(a*r*s*ke*J1p,-1,b),b)-F(-h0*Ae*pow(b*r*s*ke*J1,-1,a),a)).denominator==1
            both+=1
            neither+=int(gcd(J1,c)>1 and gcd(J1p,c)>1)
            squared+=int(gcd(J1,c)>1 and gcd(J1p,c)>1 and any(c%(p*p)==0 for p in (2,3,5)))
        assert F(d*t1*h*B,de*J)*(be-F(1,P))-F(ell,t2*c*J1)==-F(d*t1*h*B,de*J*P)
        count+=1
        neg+=int(J<0 or h<0 or ell<0)
        div_arm+=int(d>1)
assert count>400 and both>100 and neither>100 and div_arm>40 and squared>100
assert F(-58041,64)+700==F(-13241,64)
print(count,both,neither,squared,neg,div_arm,F(-13241,64))
