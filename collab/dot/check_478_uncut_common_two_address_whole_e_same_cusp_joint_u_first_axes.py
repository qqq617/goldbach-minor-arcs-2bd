#!/usr/bin/env python3
from math import gcd,lcm
from random import Random
R=Random(478201)
primes=(3,5,7,11,13,17,19)
ran=0
cases=set()
for _ in range(12000):
    r,s,t1,t2=R.sample(primes,4)
    D,P=r*t1,s*t2
    C,B=r*s,t1*t2
    u=R.choice((r,s,r*s,r*r*s,r*s*s))*R.randrange(1,16)
    if gcd(u,t1*t2)!=1:
        continue
    A=R.choice([x for x in range(1,120) if gcd(x,u*D*P)==1])
    y=R.choice([x for x in range(1,330) if gcd(x,D*P*u)==1])
    iy=pow(y,-1,D*P*u)
    H0=y+D*u*R.randrange(-12,13)
    k=R.choice([x for x in range(-9,10) if x and gcd(x,t1*t2)==1])
    H1=H0+u*k
    if gcd(H1,P*u)!=1:
        continue
    # J classes force the literal two neutral congruences.
    J=A*iy%(B*u)+B*u*R.randrange(-10,11)
    N0,N1=(H0*J-A)//u,(H1*J-A)//u
    if not J or not N0 or not N1 or gcd(J*N0*N1,C)!=1:
        continue
    assert lcm(D*u,P*u)==D*P*u and gcd(D*u,P*u)==u
    # Rechoose an actual CRT y if its second class differs from the first y.
    y=(H0+D*u*((H1-H0)//u)*pow(D,-1,P))%(D*P*u)
    if gcd(y,D*P*u)!=1:
        continue
    iy=pow(y,-1,D*P*u)
    J=A*iy%(B*u)+B*u*R.randrange(-10,11)
    N0,N1=(H0*J-A)//u,(H1*J-A)//u
    if not J or not N0 or not N1 or gcd(J*N0*N1,C)!=1:
        continue
    assert t1 and N0%t1==0 and N1%t2==0
    bv=(J-A*iy)//u
    j=-bv+C*R.randrange(-3,4)
    Jp=J+u*j
    assert (Jp-A*iy)%(C*u)==0
    for p,H,N in ((r,H0,N0),(s,H1,N1)):
        assert (H*iy-1)%(p*u)==0
        assert (H*bv-N)%p==0
        al=A*pow(N,-1,p)%p
        assert (u+al)%p
        assert (bv-J*pow((u+al)%p,-1,p))%p==0
        if u%p==0:
            assert (bv-J*N*pow(A,-1,p))%p==0
            assert (Jp-A*pow(H,-1,p*u))%(p*u)==0
        assert (H*Jp-A)%(p*u)==0
    cases.add((u%r==0,u%s==0))
    ran+=1
assert ran>100 and cases=={(True,False),(False,True),(True,True)}
print(ran,"true shared-u CRT checks incl. three residue options and prime powers")
