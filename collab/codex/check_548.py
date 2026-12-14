"""Position injection, exceptional class and arbitrary sparse Fourier projectors."""
from itertools import product
from math import gcd, pi
from cmath import exp
from fractions import Fraction as Q


def e(x):
    return exp(2j*pi*x)


def finite():
    positions=exception=tests=0
    err=0.
    for A,u,r in product((40,42,90,101),(7,11,13),(17,19,23)):
        if gcd(A,u*r)>1:
            continue
        seen=set()
        for l in range(2,u):
            c=u*r
            x0=-A*pow(l,-1,u)%u
            for a in range(1,r):
                x1=A*(u*a-1)*pow(l,-1,r)%r
                x=(x0*r*pow(r,-1,u)+x1*u*pow(u,-1,r))%c
                assert x and x not in seen
                seen.add(x)
                if a*u%r==1:
                    exception+=1
                    assert gcd(x,c)==r
                else:
                    assert gcd(x,c)==1
                for g in range(1,u):
                    d=u-l*g
                    if d%r==0 or d*a%r!=1:
                        continue
                    assert x==A*g*pow(d,-1,c)%c
                    positions+=1
            for J in ((-3,-2,0,2,3),(-4,1,3),(-2,-1,0,1,2)):
                co={j:(1+.03j*j)*e((j*u*pow(r,-1,l)%l)/l) for j in J}
                mass=0.
                for a in range(1,r):
                    t=pow(a,-1,r)*pow(l,-1,r)%r
                    d=(u*r*pow(r,-1,l)+pow(a,-1,r)*l*pow(l,-1,r))%(l*r)
                    z=sum(co[j]*e((t*j%r)/r) for j in J)
                    y=sum((1+.03j*j)*e((d*j%(l*r))/(l*r)) for j in J)
                    err=max(err,abs(z-y))
                    mass+=abs(z)**2
                rhs=r*sum(abs(t)**2 for t in co.values())
                assert mass<=rhs+1.e-8
                err=max(err,abs(rhs-mass-abs(sum(co.values()))**2))
                tests+=1
    assert err<1.e-8
    print('lifts, exceptional classes, sparse sets, error',positions,exception,tests,err)
    for s,f,h in product((299890,300185),(27340,27835),(152240,152735)):
        assert 2*s-f-2*h>=266475 and f+266000+2*h-2*s<=-475
    assert (Q(275,10000)+Q(2665,10000)+2*Q(1525,10000)-Q(6,10))/2==-Q(5,10000)
    print('short cutoff corners',8)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(548,'SparseRowsOfTheLastAdditiveFrequency')
