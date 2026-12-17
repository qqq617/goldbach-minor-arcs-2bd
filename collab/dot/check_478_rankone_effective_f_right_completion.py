#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
import random
P=10**6
B=(146161,147033,147325,499179,60769,147650)
J=[]
for v in product((-5,5),repeat=6):
    a,b,c,pi,e,s=[F(x+y,P) for x,y in zip(B,v)]
    nu=a+b+c; h=nu+pi+e+s-1; f_g=nu-pi-e+s
    J.append((4*s+h-1+F(256000,P),4*s+h-f_g-1+F(287000,P),
              2*s+h+nu-f_g-1+F(97500,P)))
assert tuple(map(max,zip(*J)))==tuple(F(x,P) for x in (-5233,-2464,-46740))
print('corners',tuple(map(max,zip(*J))))

# Exact exponent multiplicities; never use numerical roots of unity.
r,s,rp,t=2,3,5,7
L=r*s*rp*t; st=s*t; P_o=r*rp
R=random.Random(391478)
slots=0
for f,A,gamma in ((11**2*13,11*13,17),(11**3*13,11*13,17),
                  (11*13,13,17),(11*13,11*13,17),(11*13,11,17),
                  (11**2*13,121,221),(11**2*13,11,-221)):
    a=gcd(f,A*gamma); m=f//a; n=A*gamma//a; q=m*L
    fc=f*L
    assert gcd(f,L)==gcd(A,L)==gcd(gamma,L)==gcd(n,q)==1
    missing=[v for v in (11,13) if f%v==0 and m%v]
    divisors=[(1,1)]
    for v in missing:divisors.extend((d*v,-mu) for d,mu in list(divisors))
    for eps in (-1,1):
        g=R.randrange(1,17)
        c=(-eps*f*g*pow(m*st,-1,P_o)%P_o)*(m*st)
        c0=(-eps*f*g*pow(f*st,-1,P_o)%P_o)*(f*st)
        assert c0%q==c
        for eta in range(-17,18):
            sieved=sum(mu for d,mu in divisors if eta%d==0)
            assert (gcd(eta+c,q)==1 and sieved==1)==(gcd(eta+c0,fc)==1)
            if gcd(eta+c0,fc)==1:
                assert (-A*gamma*pow(eta+c0,-1,fc))%fc == a*((-n*pow(eta+c,-1,q))%q)
        for d,mu in divisors:
            di=pow(d,-1,q)
            for k in (0,1,-1,P_o,s*t,-11,31):
                constant=(-k*c*di)%q
                assert F(constant,q)%1==F(eps*a*g*k*pow(d*st,-1,P_o),P_o)%1
                for z in (0,1,-1,*[R.randrange(-q,q) for _ in range(49)]):
                    if gcd(d*z+c,q)!=1: continue
                    x=(z+c*di)%q
                    assert gcd(x,q)==1
                    assert (-n*pow(d*z+c,-1,q)+k*z)%q == (-n*di*pow(x,-1,q)+k*x+constant)%q
                    slots+=1
print('original fL reduction, extra unit IE, and translated complete residues:',slots)

periods=0
for _ in range(300):
    P_o=R.choice((35,77,143,299))
    v=R.randrange(1,P_o)
    if gcd(v,P_o)!=1: continue
    G=R.randrange(1,1+P_o//2)
    J=R.randrange(-3*P_o,3*P_o)
    width=R.randrange(0,4*P_o)
    def h(k):
        e=(v*k)%P_o
        b=min(e,P_o-e)
        return min(F(1),F(P_o,G*b)) if b else F(1)
    baseline=sum(h(k) for k in range(P_o))
    assert baseline==sum(h(k) for k in range(J,J+P_o))
    assert sum(h(k) for k in range(J,J+width) if k)!=0 or width<=1
    assert sum(h(k) for k in range(J,J+width) if k) <= (width//P_o+1)*baseline
    periods+=1
print('unit periods with a zero residue, nonzero k, and signed interval endpoints:',periods)
