"""Two sifted factors and arbitrary exterior coefficients, note 498."""
from fractions import Fraction as Q
from math import gcd,prod
from itertools import product
from random import Random
from check_488 import mobius
from check_493 import ds


def rough(n):
    for p in (2,3,5,7,11,13):
        while n%p==0:n//=p
    return n


def weight(b,e):
    return Q((b*e+3*b+2*e)%13-6,6)


def split():
    rng=Random(7898)
    total=nonempty=shifted=0
    for _ in range(3200):
        a=prod(rng.sample([3,5,7,11,13],3))
        b=rng.choice([29,31,37])
        h=rng.randint(1,2200)*rng.choice([1,b,23*19])
        if gcd(a,h)>1:continue
        y=a*h
        e0=rng.randint(0,100)
        e1=e0+rng.choice((0,1,13,120,700,5103))
        lhs=Q(0)
        for e in ds(y):
            if e0<e<=e1:
                lhs+=mobius(e)*weight(b,rough(e))*(int(y%(b*e)==0)-Q(1,b))
                if rough(e)>1 and e>rough(e):shifted+=1
        rhs=Q(0)
        for d,j in product(ds(a),ds(h)):
            assert (e0<d*j<=e1)==(e0//j<d<=e1//j)
            assert rough(d*j)==rough(j)
            assert (h%(b*j)==0)==(y%(b*d*j)==0)
            if e0//j<d<=e1//j:
                rhs+=mobius(d)*mobius(j)*weight(b,rough(j))*(int(h%(b*j)==0)-Q(1,b))
        assert lhs==rhs
        total+=1
        nonempty+=int(lhs!=0)
    print('moving endpoints, nonzero sums, mixed factors',total,nonempty,shifted)


def atomic():
    n=m=0
    for P in (3,15,35,105,165,385):
        divisors=ds(P)
        prefix=[Q(0)]
        for a in range(1,602):
            prefix.append(prefix[-1]+Q(int(gcd(a,P)==1),a))
        harm=[Q(0)]
        for i in range(1,602):
            harm.append(harm[-1]+Q(1,i))
        for E,width in product(range(1,190,3),(0,1,2,29,200)):
            F=E+width
            exact=sum(Q(mobius(d),d)*(harm[F//d]-harm[E//d]) for d in divisors)
            assert prefix[F]-prefix[E]==exact
            n+=1
            for e,z in product(range(E+1,F+1),range(1,12)):
                assert (gcd(P,e*z)==1)==(gcd(P,e)==1 and gcd(P,z)==1)
                m+=1
    print('short harmonic intervals, two-factor tests',n,m)


def scale():
    n=0
    for i,j in product(range(1,150),range(1,90)):
        eta=Q(i,100)
        epsilon=min(Q(1,8),eta/9)
        gamma=Q(1,2)-epsilon*j/90
        theta=Q(1,2)-epsilon/8
        assert -2*gamma+eta/4<-1+eta
        if gamma>=theta:continue
        assert theta<Q(1,2)
        assert 1-Q(1,4)-Q(1,2)-Q(1,10)==Q(3,20)
        n+=1
    print('logarithmic and sieve margins',n)


def finite():
    split()
    atomic()
    scale()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(498,'SiftingBothDivisorFactors')
