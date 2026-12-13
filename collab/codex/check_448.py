"""Uniform left pair corrections in the boxes of 446; all units are 10^-6."""
from itertools import product
from fractions import Fraction as Q
from math import gcd,lcm,prod
from check_446 import marker_check


def bounds():
    # Vertices may violate x+y+z+t=1. All inequalities are verified on the outer box.
    count=0
    for y,p,e in product((259950,260050),(499950,500000),(62450,62500)):
        q=p+e
        for r0,d0 in ((145025,200300),(148400,198700)):
            for r,d in product((133600,r0),(197200,d0)):
                f=y+r+d-q
                h=2*q+f-1000000
                assert f>=150 and 3*f+2*q-y<=999800
                assert 4*q+5*f+2*y<=2999200
                assert 2*q+2*f+3*y<=1999600
                assert max(10*y-27*h,20*y-67*h)<=0
                assert marker_check(Q(y,10),Q(f,10),Q(q,10))>=0
                count+=1
    print('417 vertices',count)
    count=0
    for xx,low,high,d1,d2 in (
        (150000,299950-148400,300050-133600,198700,200300),
        (156000,286950//2,290050-133600,204200,210300)):
        for x,p,e,s,d in product((xx-50,xx+50),(499950,500000),(62450,62500),
                                (low,high),(d1,d2)):
            v=x+s+e
            q=p+e
            assert d<=250000 and v+d>=q+150 and 2*v+d<=999800 and v+q<=995000
            count+=1
    print('398 vertices',count)
    assert 267050<2*133600 and 300050<3*133600
    assert 300050-148400==151650


def mu(n):
    t=1
    for i in range(2,n+1):
        if n%i:continue
        n//=i
        if n%i==0:return 0
        t=-t
    return t


def divisors(n):
    return [i for i in range(1,n+1) if n%i==0]


def joint(B,e,cut):
    return sum(prod(map(mu,d)) for d in product(*(divisors(b) for b in B),divisors(e),divisors(e))
               if prod(d)<=cut and e%(d[-1]*d[-2])==0)


def check_small():
    # Simulate the expansion with z0=3 and unrestricted order of inclusion-exclusion.
    count=0
    for B in product(range(1,13),repeat=2):
      for e,cut in product((1,2,4,5,6,10,12),(1,3,8,12)):
        lhs=joint(B,e,cut)*int(gcd(prod(B),6)==1)
        rhs=0
        for d in product(*(divisors(b) for b in B),divisors(e),divisors(e)):
            if prod(d)>cut or e%(d[-1]*d[-2]):continue
            for a in product(divisors(6),repeat=len(B)):
                if all(b%lcm(u,v)==0 for b,u,v in zip(B,d,a)):
                    rhs+=prod(map(mu,d+a))
        assert lhs==rhs
        count+=1
    print('joint lcm checks',count)
    # The two prime positions are ordered in the expanded pair.
    for B in range(7,140):
        rows=[(p,B//p) for p in divisors(B) if 2<=p<=12 and 2<=B//p<=12]
        assert 2*sum(p<q for p,q in rows)==sum(p!=q for p,q in rows)


def finite():
    bounds()
    check_small()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(448,'IntegerRectangleBoxes')
