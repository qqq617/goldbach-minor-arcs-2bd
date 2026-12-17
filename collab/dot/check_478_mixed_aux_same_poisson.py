#!/usr/bin/env python3
from fractions import Fraction as F
import random, math
Z=random.Random(478)
for k in range(8000):
    r,s,rp,t=Z.sample((11,13,17,19,23,29),4)
    p,P,L=r*s,r*rp,r*s*rp*t
    NR=2**Z.randrange(0,4)*3**Z.randrange(0,4)
    w=5**Z.randrange(0,4)*7**Z.randrange(0,4)
    Rc=L*NR; q=Rc*w
    dc=Rc*(pow(Rc,-1,w)%w) if w>1 else Rc
    bc=(dc-1)//w; v0=dc//Rc
    assert dc==w*bc+1
    assert w* (-w*bc)+q*v0==w  # exact relative Atkin-Lehner numerator
    f=Z.choice((1,2,3,r,s,rp,t,t*t,r*t,2*r))
    C=Rc*f
    x=Z.randrange(1,C)
    while math.gcd(x,C)>1:x=Z.randrange(1,C)
    a=pow(w*x,-1,C)+C*Z.randrange(-2,3)
    b=(w*a*x-1)//C
    # Multiply (1/sqrt(w))*[[w*a,b],[q*f,w*x]] by W_w^{-1}.
    gamma=(-w*a*bc+Rc*b,-a*v0+b,q*(x-f*bc),-Rc*f*v0+w*x)
    assert gamma[0]*gamma[3]-gamma[1]*gamma[2]==1 and gamma[2]%q==0
    A,B,C1,D1=gamma
    assert (A*w-B*q,A*v0-B*w*bc,C1*w-D1*q,C1*v0-D1*w*bc)==(w*a,b,q*f,w*x)
    d1=2**Z.randrange(0,3); d3=2**Z.randrange(0,d1.bit_length())
    cA=3**Z.randrange(0,3)
    l2,r1,r2=[Z.choice((1,2,4,9)) for j in range(3)]
    Qn=d1*cA*l2*r1*r2
    ell,nell=(31,37) if Z.randrange(2) else (1,37)
    n=ell*nell; A=Qn*n
    assert math.gcd(n,q)==math.gcd(nell,q)==1 and math.gcd(w,C)==1
    d,E,g=(Z.choice((1,2,3,4,9)) for j in range(3))
    D=Z.choice((-1,1))*d1//d3*E*l2*d
    B0=d3*r2; U0=Z.choice((-1,1))*E*cA*r1*d*g
    alpha=(q//p)*Z.randrange(-20,21)
    beta=(Rc//P)*(U0*pow(B0*(Rc//P),-1,P)%P)
    assert alpha%(NR*w)==beta%NR==0
    h=(alpha*D*pow(ell,-1,p))%p+Z.randrange(-2,3)*p
    xi=(nell*pow(w*x,-1,C)-f*(Rc//p)*(alpha//(q//p)))+C*Z.randrange(-2,3)
    eta=x+f*beta+C*Z.randrange(-2,3)
    xi0=w*xi
    assert (xi0*eta-nell)%f==0 and xi and eta
    j=(xi0*eta-nell)//f
    assert j%NR==0 and (f*j+nell)%w==0
    assert (beta*xi0-alpha*eta+f*alpha*beta-j)%Rc==0
    s0=D*j+ell*h*eta
    r0=B0*s0-D*U0*xi0-f*ell*h*U0
    r1c=B0*j-U0*xi0
    assert j%t==s0%s==r0%r==r1c%rp==0
    if r1c==0: assert xi0*(B0*eta-f*U0)==B0*nell
    if s0==0: assert (D*xi0+f*ell*h)*eta==D*nell
    if r0==0: assert (D*xi0+f*ell*h)*(B0*eta-f*U0)==D*B0*nell
    assert sum(z==0 for z in (j,r1c,s0,r0))<=2
    Y,K,mu,la=3,7,F(3,5),F(5,7)
    Jv=F(q*l2*d1*d*E*p,d3*Y); Kv=F(Rc*d3*r2*P,cA*r1*d*E*K)
    assert F(nell,Rc*Rc*w)*mu*Jv/ell*la*Kv==F(A*p*P,Y*K*(cA*r1*ell)**2)*mu*la
    assert Kv/q/Qn==F(d3*P*Rc,d1*cA*cA*l2*r1*r1*d*E*K*q)
    assert P/Kv/Qn==F(d*E*K,d1*d3*l2*r2*r2*Rc)
print('8000 mixed exact-AL coset, auxiliary residue, true-carrier and scale checks')
