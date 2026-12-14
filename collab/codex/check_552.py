"""The outer r average with fixed j, single primes, and the exact Ramanujan term."""
from itertools import product
from fractions import Fraction
from cmath import exp
from math import gcd,lcm,prod,pi


def e(t):
    return exp(2j*pi*t)


def singleton(n,j):
    u=1
    d=2
    while d*d<=n:
        a=0
        while n%d==0:
            n//=d
            a+=1
        if a==1 and j%d:
            u*=d
        d+=1
    return n*u if n>1 and j%n else u


def ram(v,m):
    d=gcd(v,m)
    q=m//d
    z=d
    p=2
    while p<=q:
        if q%p==0:
            q//=p
            if q%p==0:
                return 0
            z=-z
        p+=1
    # c_m(v) = mu(m/d) phi(m)/phi(m/d)
    for p in range(2,d+1):
        if d%p==0 and (m//d)%p and all(p%a for a in range(2,p)):
            z=z//p*(p-1)
    return z


def finite():
    err=0.
    tests=nt=ns=0
    gs=list(range(4,10))
    L=lcm(*gs)
    for j,m in product((1,-6,35,60,336),(1,2)):
        wt={g:e(g*g/29)*(1+g%3)/3 for g in gs}
        lhs=sum(abs(sum(wt[g]*e((j*pow(r,-1,g)%g)/g)
                        for g in gs if gcd(g,r)==1))**(2*m) for r in range(L))/L
        rhs=0j
        for t in product(gs,repeat=2*m):
            q=lcm(*t)
            v=sum((1 if i<m else -1)*(q//g) for i,g in enumerate(t))*j
            mu=ram(v,q)
            u=singleton(prod(t),j)
            assert gcd(q,v)*u<=q and abs(mu)*u<=q
            if u>1:
                ns+=1
            z=prod(wt[g] for g in t[:m])*prod(wt[g] for g in t[m:]).conjugate()
            rhs+=z*mu/q
            nt+=1
        err=max(err,abs(lhs-rhs))
        tests+=1
    assert err<1.e-9
    for q in range(1,90):
        for v in range(0,2*q+1):
            assert abs(sum(e((a*v%q)/q) for a in range(q) if gcd(a,q)==1)-ram(v,q))<1.e-8
    print('averages, tuples, singleton, error',tests,nt,ns,err)
    for s,f in product((199815,200060),(47215,47760)):
        assert s-4*f>=8775
    print('parameter extremes and exact ratio',4,Fraction(8775,1000000))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(552,'AveragingTheInverseOverTheOuterPrime')
