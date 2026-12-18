from fractions import Fraction as F
from math import gcd, prod, tau
from cmath import exp
from random import Random

def E(x,m):
    return exp(1j*tau*((x%m)/m))

def loc(p,k,x,z):
    return E(-k*z*pow(x,-1,p),p) if x%p else 0

rng=Random(324221)
primes=(3,5,7,11)
M=prod(primes)
C={"local":0,"product":0,"shift":0,"zero_digit":0,"infinity":0}
for i in range(4381):
    d=rng.choice((2,4,8,13,16,17,19,23,26,34))
    assert gcd(d,M)==1
    eta=rng.choice([j for j in range(1,d+1) if d%j==0])
    om=rng.randrange(d)
    A=rng.randrange(-2*M,2*M)
    D=rng.randrange(-2*M,2*M)
    ks=[rng.randrange(1,p) for p in primes]
    P=1
    Q=1
    for p,k in zip(primes,ks):
        aa=A*pow(M//p,-1,p)%p
        dd=D*pow(M//p,-1,p)%p
        f=sum(loc(p,k,d*eta*b,d*t+om)*E(-aa*b-dd*t,p)
              for b in range(p) for t in range(p))/p**2
        expect=E(dd*om*pow(d,-1,p),p)*loc(p,k,-eta*D,A)/p
        assert abs(f-expect)<1.e-10
        P*=f
        Q*=loc(p,k,-eta*D,A)
        if D%p==0:
            assert loc(p,k,-eta*D,A)==0
            C["infinity"]+=1
        C["local"]+=1
    assert abs(P-E(D*om*pow(d,-1,M),M)*Q/M)<1.e-10
    C["product"]+=1
    l=F(D*om*pow(d,-1,M),M)-F(D*om,d*M)
    rr=F(-D*om*pow(M,-1,d),d)
    assert (l-rr)%1==0
    C["shift"]+=1
    q=primes[0]
    for bb in range(-2*q,2*q):
        assert int(bb%q!=0)==1-int(bb%q==0)
        C["zero_digit"]+=1
print(C)
