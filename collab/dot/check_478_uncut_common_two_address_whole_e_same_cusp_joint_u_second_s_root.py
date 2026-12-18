#!/usr/bin/env python3
"""True s-root phases, prime Gauss terms, cusp conjugation, and exact corners."""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random
Rng=Random(478025145)

def inv(a,m):
    m=abs(m)
    return pow(a,-1,m) if m>1 else 0
def same(x,y):
    return (x-y).denominator==1
def mul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def e(x):
    return exp(2j*pi*x)

ps=(3,5,7,11,13,17,19,23)
for s in ps:
    generator=next(g for g in range(1,s) if len({pow(g,j,s) for j in range(s-1)})==s-1)
    dlog={pow(generator,j,s):j for j in range(s-1)}
    for a in range(s):
        tau=[sum(e(j*dlog[y]/(s-1)+a*y/s) for y in range(1,s)) for j in range(s-1)]
        for j,z in enumerate(tau):
            mag2=(s-1)**2 if a==j==0 else (0 if a==0 else (1 if j==0 else s))
            assert abs(abs(z)**2-mag2)<1e-8
        for N in range(1,s):
            rhs=sum(tau[j]*e(2*j*dlog[N]/(s-1)) for j in range(s-1))/(s-1)
            assert abs(rhs-e(a*pow(pow(N,-1,s),2,s)/s))<1e-9
        assert all(abs(e(2*j*dlog[s-1]/(s-1))-1)<1e-9 for j in range(s-1))

for _ in range(11000):
    r,s,t1,t2=Rng.sample(ps,4)
    I=Rng.choice((1,r))
    n0=Rng.choice([j for j in range(1,60) if gcd(j,r*s*t2)==1])
    N=t1*n0
    k=Rng.choice([j for j in range(-20,21) if j and gcd(j,r*s*t1*t2*N)==1])
    z=Rng.randrange(-60,61)
    A=Rng.choice([j for j in range(1,120) if gcd(j,r*s*t1*t2*k)==1])
    xi=Rng.randrange(-95,96)
    Rr=r*t2*I*s*s
    beta=N*inv(t2,s)%s
    # Exact raw s Kloosterman phase after the s-root restriction.
    assert same(F(z*inv(k*I*N,s)*beta,s),F(z*inv(k*I*t2,s),s))
    assert same(F(xi*A*k*inv(r*t2*N*beta,s),s),F(xi*A*k*inv(r*N*N,s),s))
    w=Rng.choice([j for j in range(1,min(50,N)) if gcd(j,N)==1])
    x=k*I*s*w%N
    assert same(F(z*inv(k*I*s,N)*x+xi*A*k*inv(r*t2*s*x,N),N),
                F(z*w+xi*A*inv(Rr*w,N),N))
    P=s*t2
    p=F(-z*inv(k,I*P),I*P)+F(z*inv(k*I*t2,s),s)
    assert same(p,-F(z*inv(k*s,I*t2),I*t2))
    if I==r:
        assert same(p+F(z*inv(k*P,r),r),-F(z*inv(k*s*r,t2),t2))
    d=Rng.choice([j for j in range(1,abs(k)+1) if k%j==0])
    M=t1*d
    q=Rr*M
    b=inv(M,Rr)
    c=(1-M*b)//Rr
    W=[[Rr,-b],[q,Rr*c]]
    adj=[[Rr*c,b],[-q,Rr]]
    g=[[Rng.randrange(-20,21),Rng.randrange(-20,21)],
       [q*Rng.randrange(-6,7),Rng.randrange(-20,21)]]
    p1=mul(g,W)
    assert p1[1][0]%(M*Rr)==0 and (p1[1][0]//(M*Rr)-g[1][1])%s==0
    gg=mul(mul(adj,g),W)
    assert all(z0%Rr==0 for row in gg for z0 in row)
    K=[[z0//Rr for z0 in row] for row in gg]
    assert K[1][0]%q==0
    assert K[0][0]%s==g[1][1]%s and K[1][1]%s==g[0][0]%s

T=1000000
th=F(7,64)
sig=(F(147645,T),F(147655,T))
gg=(F(27200,T),F(28250,T))
upper=[]
for v,i,character_mass,want in ((F(25000,T),0,1,-34475),
                               (F(145000,T),1,1,-172750),
                               (F(145000,T),0,0,-172750)):
    got=max(F(5-i+character_mass,2)*a-(1+b)/2+v/2+th/2 for a,b in product(sig,gg))
    assert got==F(want,10*T)
    upper.append(got)
margin=min(3*a-b/2-F(1,4) for a,b in product(sig,gg))
assert margin==F(178810,T)
print("Prime Gauss, 11000 s-root/cusp checks, budgets",upper,"exception margin",margin)
