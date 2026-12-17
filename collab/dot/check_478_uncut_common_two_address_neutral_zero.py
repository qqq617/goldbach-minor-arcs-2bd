from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

rng=Random(478654)
r,s,t1,t2=5,7,11,13
P,L=r*s,r*s*t1*t2
digit=neut=negative=0
for _ in range(24000):
    k=rng.choice((-4,-3,-2,-1,1,2,3,4))
    J=rng.randint(-60,60)
    Jp=J+k*rng.choice([i for i in range(-13,14) if i])
    if not J*Jp or gcd(J,Jp)>1 or gcd(J,k)>1: continue
    if gcd(J,r)>1 or gcd(Jp,s)>1: continue
    W=t1*rng.choice([i for i in range(-40,41) if i])
    Wp=t2*rng.choice([i for i in range(-40,41) if i])
    if (Wp-W)%k: continue
    h2=(Wp-W)//k
    kap=(Jp-J)//k
    A=h2*J-kap*W
    if not A or gcd(A,L*abs(k))>1: continue
    assert J*Wp-Jp*W==k*A
    x1=-W*pow(J,-1,r)%r
    x2=-Wp*pow(Jp,-1,s)%s
    x=x1+r*((x2-x1)*pow(r,-1,s)%s)
    legal=s*abs(J)
    assert gcd(r*Jp,legal)==1
    for h in (-4,-3,-2,-1,1,2,3,4):
        v=h*x%P
        z=(v*J+h*W)//r
        zp=(v*Jp+h*Wp)//s
        assert r*z==v*J+h*W and s*zp==v*Jp+h*Wp
        assert s*J*zp-r*Jp*z==h*k*A
        z0= -h*k*A*pow(r*Jp,-1,legal)%legal
        assert (z-z0)%legal==0
        assert (F(v,P)-F(z0,s*J)+F(h*W,P*J)).denominator==1
        digit+=1
        negative += int(J<0 or Jp<0)
    qmod=t2*abs(J)
    assert gcd(t1*Jp,qmod)==1
    for d in range(1,min(abs(A),150)+1):
        if A%d: continue
        assert (W%d==h2%d==0)==(W%d==Wp%d==0)
        if W%d or Wp%d: continue
        f,fp=W//(d*t1),Wp//(d*t2)
        assert t2*J*fp-t1*Jp*f==k*(A//d)
        assert (f+k*(A//d)*pow(t1*Jp,-1,qmod))%qmod==0
        neut+=1

rows=[]
B=F(6000)
for a,b,c,pi,eta,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
    f=a+b+c-pi-eta+s
    for g in (f-1000,f):
        w=F(1_000_000+g+s,2)
        a0=1_000_000+g+B
        e=(g+B-w/12, g+B-w/8+a0/32, g+B-w+a0/2)
        rows.append(e)
mx=tuple(max(e[i] for e in rows) for i in range(3))
assert mx==(F(-176941,12),F(-221529,32),F(-73153,2))
assert mx[1]/2+1492==F(-126041,64)
print(digit,negative,neut,len(rows),mx,'max mixed debt',mx[1]/2+1492)
