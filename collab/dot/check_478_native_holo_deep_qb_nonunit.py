#!/usr/bin/env python3
from math import gcd, lcm
from fractions import Fraction
from itertools import product
import random

def inv(z,m):
    return pow(z,-1,m) if m>1 else 0

def crt(x,m,y,n):
    return (x+m*((y-x)*inv(m,n)%n))%(m*n)

def squarefree(n):
    q=2
    while q*q<=n:
        if n%(q*q)==0: return False
        q+=1
    return True

def factors(n):
    pp=set()
    t=2
    while t*t<=n:
        if n%t==0:
            pp.add(t)
            while n%t==0:n//=t
        t+=1
    if n>1:pp.add(n)
    return pp

def valuation(n,p):
    k=0
    while n%p==0:
        n//=p;k+=1
    return k

def mobius(n):
    return (-1)**len(factors(n)) if squarefree(n) else 0

def divisors(n):
    out=[]
    q=1
    while q*q<=n:
        if n%q==0:
            out.append(q)
            if q*q!=n:out.append(n//q)
        q+=1
    return out

def aps(A,bmult,D_b,d1,cA,d3,L0,nu0):
    '''Return exact q_b indicator as coefficient of 1_E|q_b, fixed d.'''
    A2=A//d1//cA
    fixed=(d1//gcd(d1,bmult),)
    out={lcm(*fixed):1}
    def step(bs):
        nonlocal out
        new={}
        for u,uc in out.items():
            for v,vc in bs.items():
                w=lcm(u,v)
                new[w]=new.get(w,0)+uc*vc
        out={u:c for u,c in new.items() if c}
    for p in factors(A):
        exact=valuation(D_b,p)
        t=exact-valuation(bmult,p)
        if exact<valuation(A,p):
            if t<0:return {}
            step({p**t:1,p**(t+1):-1})
        elif t>0:
            step({p**t:1})
    for p in factors(L0):
        t=valuation(d1,p)-valuation(bmult,p)
        if t<0:return {}
        step({p**t:1,p**(t+1):-1})
    for p in factors(A2*nu0):
        step({1:1,p:-1})
    return out

# Fixed AP algebra, including repeated factors and exact val differences.
tests=0
random.seed(1981)
for _ in range(12000):
    A=random.choice((2**3*3**2*5,2**2*3**3*7,3**2*5**2*7,2**4*3*11))
    d1=random.choice(divisors(A))
    d3=random.choice(divisors(d1))
    if not squarefree(d3): continue
    cA=random.choice(divisors(A//d1))
    Dst=d1*cA//d3
    Db=random.choice(divisors(A))
    if Db%Dst:continue
    D=random.choice([v for v in divisors(A) if squarefree(v)])
    D_s=gcd(D,Db)
    if D_s%d3: continue
    L0=D_s//d3
    if (A//d1)%L0: continue
    d,nu0=random.randint(1,25),random.randint(1,30)
    if gcd(d,A//d1//cA)>1:continue
    step=aps(A,Dst*d,Db,d1,cA,d3,L0,nu0)
    for qb in range(1,70):
        b=Dst*d*qb
        expect=int(b%d1==0 and gcd(A,b)==Db and gcd(b//d1,L0)==1
                   and gcd(qb,A//d1//cA*nu0)==1)
        assert sum(w for v,w in step.items() if qb%v==0)==expect
        tests+=1

# True rational x-phase and m_* identity after small nonunit CRT.
r,s=17,19; p=r*s
for _ in range(60000):
    A=random.choice((2**3*3**2*5,2**2*3**3*7,3**2*5**2*7))
    d1=random.choice(divisors(A))
    d3=random.choice([u for u in divisors(d1) if squarefree(u)])
    g,d,qb,Bp,nu0=[random.randint(1,50) for _ in range(5)]
    th=(-1)**(_%2)
    if gcd(qb*g*d*Bp*nu0,p)>1: continue
    cA=random.choice(divisors(A//d1))
    Dst=d1*cA//d3
    b=th*Dst*d*qb
    if b%d1:continue
    B=d1*Bp; b1=b//d1
    M=abs(b1)*d3*p
    A2=A//(d1*cA)
    x=Bp-g*b1*crt(crt(1,r,0,s),p,0,d3)
    if gcd(x,M)>1 or gcd(Bp,p*qb)>1 or gcd(A//d1,M)!=cA:
        continue
    if gcd(nu0,qb*p)>1:continue
    C=g*th*cA*d*inv(d3,r)%r
    v=-A2*nu0*C*inv(s,r)%r
    NN=p*qb*Bp
    left=(-A2*nu0*inv(x,p*qb)*Bp+A2*nu0)%NN
    right=(A2*nu0*inv(p*qb,Bp)*p*qb+v*inv(Bp*(Bp-C*qb),r)*(NN//r))%NN
    assert left==right
    assert Fraction(A*d*nu0,M*B)==Fraction(A2*nu0,p*qb*Bp)
    assert Fraction(b*p*d*nu0,M)==Fraction(th*d1*d*nu0,d3)
    # This tests relative shape cancellation independently of any actual Y.
    assert Fraction(A2*d3*Dst,p*Bp*d1*abs(b))==Fraction(A,p*B*abs(b))
    tests+=1
assert tests>20_000, tests
print(tests, "nonunit AP/CRT/effective-shape checks")
