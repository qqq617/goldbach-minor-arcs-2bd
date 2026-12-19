"""Finite arithmetic checks for whole-ray duality and proper conductor grouping."""
from cmath import exp as cexp
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import exp, gcd, isqrt, pi

@lru_cache(None)
def factors(m):
    n=m
    data=[]
    for p in range(2,isqrt(m)+1):
        e=0
        while n%p==0:
            n//=p
            e+=1
        if e:
            data.append((p,e))
    if n>1:
        data.append((n,1))
    return tuple(data)

@lru_cache(None)
def divisors(m):
    ds=[1]
    for p,e in factors(m):
        ds=[d*p**j for d in ds for j in range(e+1)]
    return tuple(sorted(ds))

@lru_cache(None)
def mu(m):
    f=factors(m)
    return 0 if any(e>1 for p,e in f) else (-1)**len(f)

@lru_cache(None)
def J(m):
    x=F(m)
    for p,_ in factors(m):
        x*=F(p+1,p)
    return x

def indicator(m,k):
    return F(k%m==0)

def primitive_kernel(l,k):
    x=F(1)
    for p,e in factors(l):
        u=p**e
        x*=indicator(u,k)-J(u//p)/J(u)*indicator(u//p,k)
    return x

proj=0
for m in range(1,121):
    for k in range(m):
        assert sum(J(l)/J(m)*primitive_kernel(l,k)
                   for l in divisors(m))==indicator(m,k)
        proj+=1
assert proj==7260

def rho(e):
    x=F(mu(e))
    for p,_ in factors(e):
        x/=p+1
    return x

ec=ray=0
for l,h in product(range(1,81),repeat=2):
    assert J(l)/J(l*h)==sum(rho(e) for e in divisors(h)
                             if gcd(e,l)==1)/h
    ec+=1
    dsum=sum(mu(d) for d in divisors(h)
             if gcd(d,l)==gcd(h//d,l)==1)
    assert dsum==int(h==1)
    ray+=1
assert (ec,ray)==(6400,6400)

def f(x):
    return x*x*(2-x)**2 if F(1,2)<=x<=2 else F(0)

def g(y):
    return (9-y*y)**2 if abs(y)<3 else F(0)

def aweight(m,d,X,Y):
    return f(F(m,X))*g(F(d,m*Y))-f(F(m,Y))*g(F(d,m*X))

dc=0
for X,Y,d in product((2,3,5,7),(2,4,5),(0,1,3,5,8,13,15,17,24,35)):
    if d:
        direct=sum(f(F(m,X))*g(F(d//m,Y))-g(F(m,X))*f(F(d//m,Y))
                   for m in divisors(d))
        assert direct==sum(aweight(m,d,X,Y) for m in divisors(d))
        assert direct==-sum(aweight(m,d,Y,X) for m in divisors(d))
    else:
        # An arbitrary common diagonal extension is canceled on the union.
        for q in (6,15,35,105):
            assert sum(mu(a) for a in divisors(q))==0
        direct=sum(aweight(m,d,X,Y) for m in range(1,2*max(X,Y)+1))
    coeffs={}
    for m in range(1,2*max(X,Y)+1):
        for l in divisors(m):
            coeffs[l]=coeffs.get(l,0)+J(l)/J(m)*aweight(m,d,X,Y)
    assert direct==sum(w*primitive_kernel(l,d) for l,w in coeffs.items())
    dc+=1
assert dc==120

poisson=0
for q,t in ((3,5),(5,7),(5,11),(7,11)):
    M=q*t
    roots=tuple(cexp(2j*pi*y/M) for y in range(M))
    for k,kp,c in product((1,2,-1),(1,-2,3),range(1,12)):
        if gcd(k,q)>1 or gcd(kp,t)>1 or gcd(c,M)>1:
            continue
        delta=k*t-kp*q
        assert delta and gcd(delta,M)==1
        for beta in (1,2,7,delta*pow(c,-1,M)%M):
            a=beta-delta*pow(c,-1,M)
            lhs=sum(roots[(a*y)%M] for y in range(M))
            rhs=M*int((c*beta-delta)%M==0)
            assert abs(lhs-rhs)<1e-8
            poisson+=1
assert poisson==1116

def pair(x,t,a):
    b,c=(x/a)**2,(a*t)**2
    u,v=(a*x)**2,(t/a)**2
    return 2*pi*a*((b-c)*exp(-pi*(b+c))+(u-v)*exp(-pi*(u+v)))

gauss=0
for x,t,a in product((0,.1,.3,1.,3.),(-3.,-.2,0,.2,2.),(1,2,4,8)):
    assert abs(pair(x,t,a)+pair(t,x,a))<1e-10
    gauss+=1
assert gauss==100
print(proj,ec,ray,dc,poisson,gauss)
