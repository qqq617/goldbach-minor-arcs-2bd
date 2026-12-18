#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from cmath import exp, pi
import random

e=lambda x: exp(2j*pi*x)
# Both finite residue sums are complete, with all residue normalization factors.
rows=0
for c,qm,qv in product((5,6,9),(1,2,3),(1,2,5)):
    A,B=7,1
    Lm,Lv=lcm(c,qm),lcm(c,qv)
    for x in range(c):
        if gcd(x,c)!=1: continue
        am,av=Lm//c*x+Lm//qm,Lv//c*(A*pow(B*x,-1,c))+Lv//qv
        for xi,eta in ((am,av),(am+Lm,av),(am+1,av),(am,av+1),(am-1,av-1)):
            direct=sum(e((am-xi)*m/Lm+(av-eta)*v/Lv)
                       for m in range(Lm) for v in range(Lv))
            assert abs(direct-(Lm*Lv if (xi-am)%Lm==0 and (eta-av)%Lv==0 else 0))<1e-7
            rows+=1

rng=random.Random(91702)
tested=marked=clean=share_t=0
for trial in range(16000):
    r,rp,p,pp=rng.sample((5,7,11,13,17,19,23,29),4)
    Q=r*rp*p*pp
    q1=p*r
    t=rng.choice((1,2,3,4,6,8,9,12,16,18))
    if gcd(t,Q)!=1: continue
    E={a for a in (r,rp,p,pp) if rng.randrange(2)}
    if trial%5==0:E=set()
    e1=1
    for a in E:e1*=a
    M=rng.randrange(1,80)*rng.choice((-1,1))
    b0=gcd(M,q1)
    Qprime=q1//b0
    Bset={r,pp}^E^{a for a in (p,r) if b0%a==0}
    B=1
    for a in Bset:B*=a
    c=(Q//B)*rng.randrange(1,70)
    if gcd(c,B)>1: continue
    amsign=rng.choice((-1,1))
    a1=amsign*pow(e1*p*pp,-1,t) if t>1 else 0
    b,f0,Astar=2,3,77
    if gcd(b*f0*Astar,Q)>1:continue
    beta=f0*pow(b*M,-1,Qprime) if Qprime>1 else 0
    h=gcd(t,c)
    t0=t//h
    c0=c//h
    Jc=gcd(Qprime,c)
    Js=Qprime//Jc
    B1=B//Js
    assert B%Js==0 and gcd(h,Jc)==1
    C0=c//(h*Jc)
    Lm,Lv=lcm(t,c),lcm(Qprime,c)
    assert (Lm,Lv)==(c*t0,c*Js)
    x=rng.randrange(c)
    if gcd(x,c)>1:continue
    xi=t0*x+c0*a1+rng.randrange(-4,5)*Lm
    eta=Js*Astar*pow(B*x,-1,c)+(c//Jc)*beta+rng.randrange(-4,5)*Lv
    assert (xi-c0*a1)%t0==0 and ((xi-c0*a1)//t0-x)%c==0
    dif=B1*xi*eta-Astar*t0
    assert dif%C0==0
    K=dif//C0
    VV=b*M*eta-f0*h*C0
    WW=b*M*K-h*B1*xi*f0
    assert VV%Js==WW%Jc==0
    assert VV*K-eta*WW==f0*Astar*t
    if Js>1 and Jc>1:
        assert VV*WW!=0
    if (B1*xi*eta)*VV*WW!=0:
        for a in (r,rp,p,pp):
            if Js%a==0: assert VV%a==0
            elif Jc%a==0: assert WW%a==0
            else: assert C0%a==0 or (B1*xi*eta)%a==0
    if E and b0==1:marked+=1
    if e1==b0==1:
        assert (K-amsign*eta)%t0==0
        z=(K-amsign*eta)//t0
        assert eta and (t0*(Astar+C0*z))%eta==0
        assert Astar+C0*z!=0
        clean+=1
    share_t+=h>1
    tested+=1

marked_exponent=[]
for x,y,d,pi_,eta_ in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=x+y
    Fb=N-(pi_+eta_-d)
    marked_exponent.append(Fb-d)
assert max(marked_exponent)==F('-.152300')
print(f"{rows} both-period normalizations; {tested} exact carrier rows ({marked} marked, {clean} clean, {share_t} shared t)")
print(f"Marked exact corner {float(max(marked_exponent)):.6f}; clean centered top scaffold 0 (not strict)")
