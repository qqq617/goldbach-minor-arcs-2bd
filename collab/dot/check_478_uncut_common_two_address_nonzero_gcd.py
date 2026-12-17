from fractions import Fraction as F
from math import gcd,lcm
from random import Random

rng=Random(478680)
r,s,t1,t2=5,7,11,13
P,L=r*s,r*s*t1*t2
n=gen=zero=negative=0
for _ in range(22000):
    k=rng.choice((-6,-4,-3,-2,-1,1,2,3,4,6))
    J=rng.randint(-60,60)
    kap=rng.choice([i for i in range(-13,14) if i])
    Jp=J+k*kap
    if not J*Jp or gcd(J,r)>1 or gcd(Jp,s)>1: continue
    W=t1*rng.choice([i for i in range(-40,41) if i])
    Wp=t2*rng.choice([i for i in range(-40,41) if i])
    if (Wp-W)%k: continue
    Ab=((Wp-W)//k)*J-kap*W
    if Ab<=0 or gcd(Ab,L)>1: continue
    delta,b=rng.choice((1,2,3,4,6)),rng.choice((1,2,3,4,6))
    g=gcd(J,Jp)
    e=gcd(g,kap)
    assert g==gcd(J,k*kap) and Ab%e==0 and k%(g//e)==0
    assert lcm(abs(J)//gcd(J,kap),t2*abs(J)//g)==t2*abs(J)//e
    assert (Jp//g-J//g)%(abs(k)//gcd(g,k))==0
    if gcd(J,k)==1:
        assert Ab%g==0 and e==g and gcd(g,k)==1
    DD=delta*g
    beta=0 if DD==1 else (pow(P,-1,DD)+DD//2)%DD-DD//2
    d=rng.choice([i for i in range(1,min(Ab,80)+1) if Ab%i==0])
    for h in (-4,-1,1,4):
        Qs=t2*J//e
        fphase=F(d*t1*h*b,delta*J)*(beta-F(1,P))
        centre=Qs*fphase
        assert centre==F(d*t1*t2*h*b,delta*e)*(beta-F(1,P))
        for ell in (-3,-1,0,1,3, d*t1*t2*h*b*beta//(delta*e)):
            la=delta*e*ell-d*t1*t2*h*b*beta
            assert delta*e*(ell-centre)==la+F(d*t1*t2*h*b,P)
            assert (P*la+d*t1*t2*h*b)%(delta*e)==0
            if not la:
                assert (d*h*b)%(delta*e)==0
                zero+=1
            n+=1
            gen+=int(gcd(Ab,k)>1)
            negative+=int(J<0 or h<0 or ell<0)
assert n>5000 and gen>200 and zero>50

smax=147655
full=2000-2*4000
small=6000+smax-2*80500
assert (full,small)==(-6000,-7345)
assert (F(full,2)+1492,F(small,2)+1492)==(F(-1508),F(-4361,2))
print(n,gen,zero,negative,(full,small))
