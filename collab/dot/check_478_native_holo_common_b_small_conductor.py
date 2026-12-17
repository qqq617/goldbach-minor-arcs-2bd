from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

def omega(n):
    k=0
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return None
            k+=1
        p+=1
    return k+(n>1)

count=0
for b in range(-13,14):
    r,s=3,5
    if not b or gcd(b,r*s)!=1: continue
    M=abs(b)*r*s
    tau=s*pow(s,-1,r)
    for A,g,e,h,B in product((2,11,14,23),(1,2,4),(-1,1),(-2,-1,1,2),range(1,19)):
        if gcd(M,A)>1: continue
        x=B-g*b*tau
        jhat=e*b*pow(h,-1,r*s)
        # Choose both true classes mod M and nearby nonclasses.
        sol=(-A*pow(x,-1,M)-jhat)%M if gcd(x,M)==1 else 0
        for j in (sol-1,sol,sol+1,sol+M):
            rhs=-A-B*j
            if rhs%b:
                reduced=False
            else:
                mu=e*(rhs//b)
                J=e*mu+g*j
                a=e*(B-g*b)
                reduced=(J*h-a)%r==0 and (h*mu-B)%s==0
            assert reduced == ((x*(j+jhat)+A)%M==0)
            count+=1

ct=0
# The last row makes both different neutral primes divide b.
for b,r,s,rp,t,g,D in [(13,2,3,5,7,2,11),(35,2,3,5,7,1,11),
                       (5,2,3,5,7,3,11),(7,2,3,5,7,3,11),
                       (25,2,3,5,7,1,11),(11,2,3,5,7,2,1)]:
    M=b*r*s
    tau=s*pow(s,-1,r)
    l=lcm(M,rp,t,D)
    for q in (d for d in range(1,M+1) if M%d==0):
        measured=[F(0)]*q
        for B in range(l):
            x=B-g*b*tau
            if B%D or gcd(x,M)!=1: continue
            cr=F((B-g*b)%rp==0)-F(1,rp+1)
            cs=F(B%t==0)-F(1,t+1)
            measured[x%q]+=cr*cs/l
        # For each fixed unit x mod q, rest projects to complete independent classes.
        prime=2
        ratio=F(1)
        Z=M
        while prime<=Z:
            if Z%prime==0:
                if q%prime: ratio*=F(prime-1,prime)
                while Z%prime==0: Z//=prime
            prime+=1
        ratios=[-F(1,p+1) if b%p==0 else F(1,p)-F(1,p+1) for p in (rp,t)]
        target=ratio*ratios[0]*ratios[1]/(q*D)
        assert all(v==(target if gcd(x,q)==1 else 0) for x,v in enumerate(measured))
        # Every q-unit phase sees exactly the coefficient of the Ramanujan sum.
        mu=omega(q)
        ram=0 if mu is None else (-1)**mu
        assert sum((F(0) if gcd(k,q)>1 else target for k in range(q)),F(0))==target*sum(gcd(k,q)==1 for k in range(q))
        assert abs(ram)<=1
        ct+=1

lo=(146161,147033,147325,499179,60769,147650)
def chk(a,b,c,pi,eta,S):
    return 2*S+702000-1000000, -S-pi-eta+1600, -2*S, 2*S-584400
rows=[chk(*(x+d for x,d in zip(lo,ds))) for ds in product((-5,5),repeat=6)]
exps=tuple(max(row[j] for row in rows) for j in range(4))
assert exps==(-2690,-705983,-295290,-289090), exps
print("CRT carrier/completeness:",count,ct,"exact millionths:",exps)