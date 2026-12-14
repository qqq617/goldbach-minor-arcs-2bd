"""Reciprocal centers, finite short Fourier series and averaged high moments."""
from fractions import Fraction as Q
from collections import Counter
from math import gcd,lcm,pi
from cmath import exp
from itertools import combinations_with_replacement,product
from math import factorial,prod


def e(x):
    return exp(2j*pi*x)


def finite():
    positions=tests=0
    error=0.
    for u,r,A in product((11,13,17),(19,23,29),(42,60,101)):
        c=u*r
        D=4
        mass=[abs(e((A*pow(z,-1,c)%c)/c)+.3*e(z/r))**2
              if gcd(c,z)==1 else 0 for z in range(c)]
        K=c//4
        w=[abs(sum(e((k*i%c)/c) for k in range(K)))**2/K for i in range(c)]
        lhs=0.
        seen=set()
        for g in range(1,D+1):
            b=u*pow(g,-1,r)
            lhs+=sum(w[(b-z)%c]*mass[z] for z in range(c))
            for l in range(1,u//2+1):
                z=(b-l)%c
                assert z not in seen
                seen.add(z)
                d=u-l*g
                assert (g*z-d)%c==0
                if gcd(d,c)==1:
                    assert A*pow(z,-1,c)%c==A*g*pow(d,-1,c)%c
                    positions+=1
        rhs=0.
        for k in range(1-K,K):
            G=sum(e((-k*pow(g,-1,r)%r)/r) for g in range(1,D+1))
            Z=sum(mass[z]*e((k*z%c)/c) for z in range(c))
            rhs+=(1-abs(k)/K)*G*Z
        error=max(error,abs(lhs-rhs))
        tests+=1
    assert error<1.e-8
    print('positions, finite series, error',positions,tests,error)
    D=5
    W=lcm(*range(1,D+1))
    sums=Counter()
    for gx in combinations_with_replacement(range(1,D+1),10):
        sums[sum(W//g for g in gx)]+=factorial(10)//prod(factorial(m) for m in Counter(gx).values())
    assert sum(sums.values())==D**10
    diag=sum(t*t for t in sums.values())
    ex=0
    err=0.
    for r in (11,13,17,19,23,29,31,37,41,43,47):
        co=Counter()
        for z,t in sums.items():
            co[z%r]+=t
        E=sum(t*t for t in co.values())
        ex+=E-diag
        gt=sum(abs(sum(e((k*pow(g,-1,r)%r)/r) for g in range(1,D+1)))**20 for k in range(r))
        err=max(err,abs(gt/(r*E)-1))
    assert err<1.e-11 and ex<=2*(D**20-diag)
    print('rational equality, off equality, relative error',diag,ex,err)
    for s,z,q in product((299890,300185),(289950,290050),(562400,562500)):
        f=z+s-q
        h=z+s+q-1000000
        gap=h-Q(s,2)
        assert s-10*f>=21540 and gap-2700<=-Q(115,2)
        assert gap-9*310<=-Q(295,2) and gap-2800<=-Q(315,2)
    print('corners',8)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(549,'TwentiethMomentOfTheReciprocalCenters')
