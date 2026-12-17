from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
from random import Random

rng=Random(478672)
r,s,t1,t2=5,7,11,13
P,L=r*s,r*s*t1*t2
phase=lifted=common=ram_k=prog=0
for _ in range(32000):
    k=rng.choice((-4,-3,-2,-1,1,2,3,4))
    J=rng.randint(-60,60)
    kap=rng.choice([i for i in range(-13,14) if i])
    Jp=J+k*kap
    if not J*Jp or gcd(J,r)>1 or gcd(Jp,s)>1: continue
    W=t1*rng.choice([i for i in range(-40,41) if i])
    Wp=t2*rng.choice([i for i in range(-40,41) if i])
    if (Wp-W)%k: continue
    h2=(Wp-W)//k
    Ab=h2*J-kap*W
    if Ab<=0 or gcd(Ab,L)>1: continue
    delta,b=rng.choice((1,2,3,4,6)),rng.choice((1,2,3,4,6))
    gg=gcd(J,Jp)
    J1,J1p=J//gg,Jp//gg
    assert (k*Ab)%gg==0 and gcd(r*J1p,s*abs(J1))==1
    DD=delta*gg
    beta=0 if DD==1 else (pow(P,-1,DD)+DD//2)%DD-DD//2
    lam=(1-P*beta)//DD
    assert (1-P*beta)%DD==0 and (DD==1 or beta!=0)
    x1=-b*W*pow(delta*J,-1,r)%r
    x2=-b*Wp*pow(delta*Jp,-1,s)%s
    x=x1+r*((x2-x1)*pow(r,-1,s)%s)
    assert J1*Wp-J1p*W==k*Ab//gg
    for h in (-4,-3,-2,-1,1,2,3,4):
        v=h*x%P
        z=(v*delta*J+h*b*W)//r
        zp=(v*delta*Jp+h*b*Wp)//s
        assert r*z==v*delta*J+h*b*W and s*zp==v*delta*Jp+h*b*Wp
        assert s*J1*zp-r*J1p*z==h*b*k*Ab//gg
        z0= -(h*b*k*Ab//gg)*pow(r*J1p,-1,s*abs(J1))%(s*abs(J1))
        assert (z-z0)%(s*abs(J1))==0
        assert (h*b*W-r*z0)%J1==0
        t=(z-z0)//(s*J1)
        assert (t-beta*((h*b*W-r*z0)//J1))%DD==0
        rhs=F(lam*z0,s*J1)+F(h*b*W,delta*J)*(beta-F(1,P))
        assert (F(v,P)-rhs).denominator==1
        phase+=1
        lifted+=int(DD>1)
        common+=int(gg>1)
        ram_k+=int(gcd(k,Ab)>1)
    assert gcd(t1,J)==gcd(t2,Jp)==1
    M=lcm(abs(J)//gcd(J,kap), t2*abs(J)//gg)
    for d in range(1,min(Ab,80)+1):
        if Ab%d: continue
        sols=set()
        for f in (-11,-7,-2,0,1,4,8,11,17):
            w=d*t1*f
            first=Ab+kap*w
            real=False
            if first%J==0:
                h20=first//J
                real=h20%d==0 and (w+k*h20)%(d*t2)==0
            a=Ab//d+kap*t1*f
            swift=a%J==0 and (Jp*t1*f+k*(Ab//d))%(t2*J)==0
            assert real==swift
            if swift: sols.add(f%M)
            prog+=1
        assert len(sols)<=1

rows=[]
for a,b,c,pi,eta,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
    f=a+b+c-pi-eta+s
    for g,tax in product((f-1000,f),(0,2000)):
        w=F(1_000_000-tax+g+s,2)
        a0=F(1_000_000+g+6000)
        rows.append((g+6000-w/12,g+6000-w/8+a0/32,g+6000-w+a0/2))
mx=tuple(max(row[i] for row in rows) for i in range(3))
assert mx==(F(-175941,12),F(-217529,32),F(-71153,2))
assert mx[1]/2+1492==F(-122041,64)
assert phase>5000 and min(lifted,common,ram_k)>200
print(phase,lifted,common,ram_k,prog,len(rows),mx,mx[1]/2+1492)
