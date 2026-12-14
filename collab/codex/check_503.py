"""Conductor extraction, excluded primes and primitive moments for note 503."""
from check_500 import primes
from check_493 import ds, phi
from check_488 import mobius
from check_502 import characters
from random import Random
from fractions import Fraction as Q
from math import gcd,prod,pi
from cmath import exp
from collections import Counter


def bad(a):
    u=1
    for p in primes(a):
        t=1
        while a%(t*p)==0:t*=p
        if t>=p**3:u*=t
    return u


def conductors():
    rng=Random(982)
    rows=shared=actions=0
    for _ in range(7000):
        A=rng.randint(2,10000)
        d=rng.randint(1,100)
        f=rng.choice(list(ds(A*d)))
        assert bad(A)*d**3%bad(f)==0
        assert (A*d%f==0)==(A%(f//gcd(f,d))==0)
        g=rng.randint(1,10000)
        assert (A*d%g==0)==(A%(g//gcd(g,d))==0)
        shared+=gcd(f,d)>1
        rows+=1
    for p in (3,5,7,11,13):
        for chi in characters(p):
            for d in range(1,60):
                q=p*d
                N=rng.randint(1,120)
                a=sum(chi[t%p] for t in range(1,N+1) if gcd(t,q)==1)
                b=sum(mobius(k)*chi[k%p]*sum(chi[t%p] for t in range(1,N//k+1))
                      for k in ds(q) if k%p)
                assert abs(a-b)<1e-8
                actions+=1
    print('cube tests, shared conductors, imprimitive sums',rows,shared,actions)


def moments():
    rng=Random(7)
    rows=comp=0
    for _ in range(85):
        M=rng.randrange(2,13)
        r=rng.randrange(2,5)
        zs=Counter({1:1})
        for _ in range(r):
            nxt=Counter()
            for u,c in zs.items():
                for v in range(1,M+1):nxt[u*v]+=c
            zs=nxt
        assert sum(zs.values())==M**r
        left=right=0
        for p in (3,5,7,11,13,17):
            T=[sum(c*exp(2j*pi*((n*a)%p)/p) for n,c in zs.items()) for a in range(p)]
            right+=sum(abs(s)**2 for s in T[1:])
            for chi in characters(p):
                f=sum(chi[n%p] for n in range(1,M+1))
                g=sum(c*chi[n%p] for n,c in zs.items())
                gauss=sum(chi[a].conjugate()*exp(2j*pi*a/p) for a in range(1,p))
                rec=sum(chi[a].conjugate()*T[a] for a in range(1,p))/gauss
                assert abs(f**r-g)<1e-7 and abs(g-rec)<1e-7
                left+=p/phi(p)*abs(g)**2
                comp+=1
        assert left<=right+1e-6 and right<=(17**2+4*pi*M**r)*sum(a*a for a in zs.values())
        rows+=1
    print('primitive moment checks, Gauss reconstructions',rows,comp)


def margins():
    count=0
    for i in range(1,121):
        b=Q(i,365)
        for j in range(1,121):
            e=b*j/121
            h=b-e/16
            assert -h/3+(3*b-e/2)/9==-5*e/144
            assert h-(4*b-e/2)/4==e/16
            assert 1000*(b-e)/10000<(b-e)/3<(b+e)/2-e
            count+=1
    print('length and density checks',count)


def finite():
    conductors()
    moments()
    margins()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(503,'SparseShortConductors')
