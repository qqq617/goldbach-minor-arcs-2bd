#!/usr/bin/env python3
"""Exact finite audits for #478 joint-u Poisson and small alias component."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from random import Random

def inv(a, m):
    m = abs(m)
    return pow(a, -1, m) if m > 1 else 0

def coprime(*x):
    a,*rest=x
    return all(gcd(a,b)==1 for b in rest)

def dset(n):
    return [d for d in range(1,n+1) if n%d==0]

def mob(n):
    ans = 1
    p = 2
    while p*p <= n:
        if n%p==0:
            n//=p
            if n%p==0:
                return 0
            ans=-ans
        p+=1
    return ans if n==1 else -ans

R=Random(4780318)
primes=(3,5,7,11,13,17,19,23)
kt=0
rec=0
for _ in range(18000):
    r,s=R.sample(primes,2)
    C=r*s
    J=R.choice([v for v in range(-35,36) if v and gcd(v,C)==1])
    N0=R.choice([v for v in range(-59,60) if v and gcd(v,C*J)==1])
    k=R.choice([v for v in range(-11,12) if v and gcd(v,N0)==1])
    N1=N0+k*J
    if not N1 or gcd(N1,C)!=1:
        continue
    A=R.choice([v for v in range(1,170) if gcd(v,C)==1])
    h=R.choice([v for v in range(-17,18) if v and gcd(v,C)==1])
    xi=R.randrange(-C,C+1)
    v0=(-A*inv(N0,J))%abs(J)
    # Three-local alias phase and signed reciprocity.
    lhs=F(xi*v0*inv(C,J),J)-F(xi*A*inv(s*J*N0,r),r)-F(xi*A*inv(r*J*N1,s),s)
    rhs=F(xi*A*k*inv(r*N1,s*N0),s*N0)-F(xi*A,J*C*N0)
    assert (lhs-rhs).denominator==1
    # Each local F-p condition and the two original structural residues.
    for p,Ni in ((r,N0),(s,N1)):
        cp=inv(C//p,p)
        dp=xi*inv(J*(C//p),p)
        ap=A*inv(Ni,p)%p
        u0_removed = h*cp*J*inv(ap,p)%p
        lhs=Counter((dp*w+h*cp*J*inv(w+ap,p))%p
                    for w in range(1,p) if (w+ap)%p)
        rhs=Counter((-dp*ap+xi*cp*z+h*cp*inv(z,p))%p
                    for z in range(1,p))
        rhs[u0_removed]-=1
        assert lhs==+rhs
        for u in range(p):
            H=(A+u*Ni)*inv(J,p)%p
            assert (H==0) == ((u+ap)%p==0)
            if H:
                assert (Ni*inv(H,p)-J*inv(u+ap,p))%p==0
        if not xi:
            # Complete reciprocal trace at nonzero h: all nonzero exponents once.
            assert Counter(h*cp*inv(z,p)%p for z in range(1,p))==Counter(range(1,p))
        kt+=1
    rec+=1

for n,u in product(range(1,110),range(1,90)):
    assert sum(mob(d) for d in dset(gcd(n,u)))==int(gcd(n,u)==1)

for _ in range(12000):
    c=R.randrange(5,600)
    t,t1=(R.choice([z for z in range(-28,29) if z and gcd(z,c)==1]) for _ in range(2))
    xi=R.choice([z for z in range(-25,26) if z])
    if t==t1:
        continue
    d=gcd(t,t1)
    q=lcm(t,t1)
    eta=(t-t1)//d * (1 if t*t1>0 else -1)
    assert gcd(eta,abs(t//d*t1//d))==1
    lhs=F(xi*(inv(t,c)-inv(t1,c)),c)
    rhs=F(xi*eta*inv(c,q),q)+F(xi,c)*(F(1,t)-F(1,t1))
    assert (lhs-rhs).denominator==1
    assert gcd(xi*eta,q)<=d*gcd(xi,q)
    assert gcd(xi,q)**2<=gcd(xi,d)**2*gcd(xi,abs(t)//d)*gcd(xi,abs(t1)//d)*gcd(xi,abs(t)//d*abs(t1)//d)
    assert gcd(xi,q)<=gcd(xi,d)*gcd(xi,abs(t)//d)*gcd(xi,abs(t1)//d)

sigma0=F(147645,1000000)
assert F(70000,1000000)-sigma0/2==F(-7645,2000000)
print(rec,"signed combined CRT cases;",kt,"local subtraction checks; reciprocal c-product, exact detector and corners")
