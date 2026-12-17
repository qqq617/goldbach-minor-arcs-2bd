#!/usr/bin/env python3
from fractions import Fraction as Fr
import math, random
R=random.Random(20261217)
for _ in range(7000):
    r,s,rp,t=R.sample((5,7,11,13,17,19,23),4)
    p,P,L=r*s,r*rp,r*s*rp*t
    auxiliary=2**R.randrange(0,4)*3**R.randrange(0,4)
    q=L*auxiliary
    d1=2**R.randrange(0,3); d3=2**R.randrange(0,d1.bit_length())
    cA=3**R.randrange(0,3)
    l2,r1,r2=[R.choice((1,2,4,9)) for j in range(3)]
    Aold=d1*cA*l2*r1*r2
    ell,nell=(29,31) if R.randrange(2) else (1,31)
    n=ell*nell; A=Aold*n
    assert math.gcd(n,q)==math.gcd(nell,q)==1
    d,E,g=(R.choice((1,2,3,4,9)) for j in range(3))
    h1=R.randrange(-40,41)
    D=R.choice((-1,1))*d1//d3*E*l2*d
    B0=d3*r2; U0=R.choice((-1,1))*E*cA*r1*d*g
    assert math.gcd(D*B0,p*rp*t)==1
    alpha=(q//p)*h1; beta=(q//P)*(U0*pow(B0*(q//P),-1,P)%P)
    assert alpha%auxiliary==beta%auxiliary==0
    h=(alpha*D*pow(ell,-1,p))%p+R.randrange(-2,3)*p
    f=R.choice((1,2,3,r,s,rp,t,t*t,t*r))
    C=q*f
    x=R.randrange(1,C)
    while math.gcd(x,C)>1:x=R.randrange(1,C)
    xi=nell*pow(x,-1,C)-f*alpha+C*R.randrange(-2,3)
    eta=x+f*beta+C*R.randrange(-2,3)
    assert (xi*eta-nell)%f==0 and xi and eta
    k=(xi*eta-nell)//f
    G1=B0*k-U0*xi; G2=D*k+ell*h*eta
    G3=B0*G2-D*U0*xi-f*ell*h*U0
    assert k%t==G1%rp==G2%s==G3%r==0
    if G1==0: assert xi*(B0*eta-f*U0)==B0*nell
    if G2==0: assert (D*xi+f*ell*h)*eta==D*nell
    if G3==0: assert (D*xi+f*ell*h)*(B0*eta-f*U0)==D*B0*nell
    assert sum(z==0 for z in (k,G1,G2,G3))<=2
    for v in (r,s):
        zs=[z for z in range(v) if (beta*xi-z*eta+f*z*beta-k)%v==0]
        assert zs==[alpha%v]
    Y,K,mu,la=3,7,Fr(3,5),Fr(5,7)
    Jv=Fr(q*l2*d1*d*E*p,d3*Y); Kv=Fr(q*d3*r2*P,cA*r1*d*E*K)
    assert Fr(nell,q*q)*mu*Jv/ell*la*Kv==Fr(A*p*P,Y*K*(cA*r1*ell)**2)*mu*la
    assert Kv/q/Aold==Fr(d3*P,d1*cA*cA*l2*r1*r1*d*E*K)
    assert P/Kv/Aold==Fr(d*E*K,d1*d3*l2*r2*r2*q)
print('7000 signed auxiliary/terminal CRT and exact scale identities')
