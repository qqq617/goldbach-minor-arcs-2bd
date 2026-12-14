"""Check the conductor split and all assignments of the primitive-ray correction."""
from itertools import product
from math import gcd,pi,prod
from cmath import exp
from fractions import Fraction as Q
from check_524 import divisors,mu
from check_520 import ray


def assignment():
    n=rows=0
    for s in [(6,5,7,11),(2,3,5,7),(6,35,11,13),(2,15,7,11)]:
        m=prod(s)
        dct={a:divisors(a) for a in s}
        table={}
        for d in product(*(dct[a] for a in s)):
            assert prod(d) not in table
            table[prod(d)]=d
            for a in d:
                assert not prod(d)%a
            n+=1
        assert sorted(table)==divisors(m)
        for X in [1,2,5,13,37,113]:
            t=1/X
            direct=sum(mu(d)*ray(t*d) for d in divisors(m))
            split=sum(prod(mu(a) for a in v)*ray(t*prod(v)) for v in table.values())
            assert abs(direct-split)<1e-11
            rows+=1
    print('divisor assignments and signed sums',n,rows)


def modes():
    pairs=part=nonunit=0
    for s in [6,10,14,15,21,30,35,42,66,105,143,210]:
        H=min(s,32)
        for c in range(1,18):
            if gcd(c,s)>1:
                continue
            for x in range(-6,7):
                if gcd(x,c)>1:
                    continue
                def weight(h):
                    return (1-(h/H)**2)**3*(1+1j*h/H)
                def f(a,h):
                    m=s//a
                    return exp(2j*pi*((-h*x*pow(c,-1,m))%m)/m)
                old=sum(weight(h)*f(1,h) for h in range(1-H,H) if h)
                new=0j
                for a in divisors(s):
                    if a>=H:
                        continue
                    for h in range(-H,H+1):
                        if not h or gcd(h,s//a)>1 or abs(h*a)>=H:
                            continue
                        assert a==gcd(a*h,s)
                        assert abs(f(1,a*h)-f(a,h))<1e-11
                        new+=weight(a*h)*f(a,h)
                        part+=1
                        nonunit+=int(a>1)
                assert abs(old-new)<1e-10
                pairs+=1
    print('frequency sums, individual modes, nonunit modes',pairs,part,nonunit)


def absorb():
    cases=0
    for x,y in product(range(1,121),range(1,20)):
        assert 32*y*(x+y)**3<=x**4+32*(96**3+4)*y**4
        R=max(x,y)-Q(x+y,8)
        assert x+y<=3*R
        cases+=1
    print('Young inequalities',cases)


def finite():
    assignment()
    modes()
    absorb()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(527,'SquarefreeFourthMomentInduction')
