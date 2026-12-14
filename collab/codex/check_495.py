"""Finite sieve periods for the avoided-band second moment, note 495."""
from fractions import Fraction as Q
from itertools import product
from math import lcm,prod,gcd
from check_488 import mobius
from check_493 import ds,phi


def kernel():
    n=0
    for A,P,E in product((6,8,12,14,30),((5,7),(11,),(7,13),(3,5,11)),range(1,51)):
        D=A*prod(P)
        ints=[d for d in range(1,E+1) if gcd(d,D)==1 and mobius(d)]
        lhs=sum(Q(mobius(i)*mobius(j),phi(lcm(i,j))) for i in ints for j in ints)
        rhs=Q(0)
        for g in ints:
            h=prod(p-2 for p in ds(g) if p>1 and len(ds(p))==2)
            inner=sum(Q(mobius(i),phi(i)) for i in ints if i<=E//g and gcd(i,g)==1)
            rhs+=Q(h,phi(g)**2)*inner**2
        assert lhs==rhs>=0
        n+=1
    print('sifted Gram sums',n)


def periods():
    n=c=0
    for A,b,r,P in product((2,8,12,20),(11,13),(17,19),((5,),(7,),(5,7))):
        if gcd(A,prod(P))>1:continue
        primes=[p for p in (2,3,5,7) if A%p]
        W=prod(primes)
        V=prod(1-Q(1+int(p in P),p) for p in primes)
        for l in (1,3,5,7,9,15,21,23,33,37,41):
            if gcd(l,A*r*b*prod(P))>1:continue
            period=lcm(l*r,W)
            start=l*(A*pow(b*l,-1,r)%r)
            actual=0
            for x in range(start,period,l*r):
                assert not (A-b*x)%r and not x%l
                actual+=int(gcd(A-b*x,W)==1 and gcd(x,prod(P))==1)
                c+=1
            expected=Q(period,l*r)*V
            for p in primes:
                if not l%p:expected*=Q(p,p-1)
            assert expected==actual
            n+=1
    print('local sieve periods and candidates',n,c)


def inverse():
    count=0
    for primes in ((3,),(5,7),(3,5,7),(5,7,11,13)):
        P=prod(primes)
        def aux(d):
            z=Q(1)
            for p in primes:
                while not d%p:
                    d//=p
                    z/=p-1
            return z if d==1 else Q(0)
        for n in range(1,2001):
            h=sum(Q(mobius(n//d),phi(n//d))*aux(d) for d in ds(n))
            assert h==Q(mobius(n)*(gcd(n,P)==1),phi(n))
            count+=1
    print('removed Euler factors',count)


def budgets():
    count=0
    for j in range(1,1001):
        ep=Q(j,10000)
        for i in range(1,16):
            g=Q(1,2)-Q(i,16)*ep
            t=Q(1,2)-ep/32
            cost=-g+Q(3,2)*(t-g)
            assert cost==1+((-1-g)+(-1-g+3*(t-g)))/2
            assert cost < -Q(1,2)+5*ep/2
            assert cost+Q(1,2)-4*ep<-3*ep/2
            count+=1
    print('exponent rows',count)


def finite():
    kernel()
    periods()
    inverse()
    budgets()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(495,'SiftedPrefixSecondMoment')
