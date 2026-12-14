"""Local CRT transforms and arithmetic of large prescribed divisors."""
from check_524 import divisors,mu
from cmath import exp
from math import gcd,pi
from fractions import Fraction as Q
from itertools import product


def modes():
    n=k=0
    for s in [6,10,14,15,21,30,35,42]:
        z=lambda h:exp(2j*pi*h/s)
        for h in range(1,5):
            if gcd(h,s)>1:
                continue
            # Combine x mod s first in the two-coordinate transform.
            for u,v in product(range(s),repeat=2):
                vals=[c for c in range(s) if gcd(c,s)==1 and (c*v-h)%s==0]
                a=sum(z(c*u%s) for c in vals)
                b=z(h*pow(v,-1,s)*u%s) if gcd(v,s)==1 else 0
                assert abs(a-b)<1e-12
                n+=1
        for h in range(1,s+1):
            a=sum(mu(d) for d in divisors(gcd(s,h)))
            assert a==int(gcd(s,h)==1)
            k+=1
    print('local CRT and frequency projections',n,k)


def large():
    arith=zero=0
    for s in [10,15,21,30,42,66,70,105,210]:
        for d,a in product(divisors(s),repeat=2):
            e=d//gcd(a,d)
            assert not (s//a)%e
            for c,x in [(1,0),(1,2),(2,1),(7,11),(11,17),(13,15)]:
                if gcd(s,c)>1:
                    continue
                for j in range(-29,30):
                    diff=x-j*c
                    if diff%(s//a):
                        continue
                    assert diff%e==0 and j%e==x*pow(c,-1,e)%e
                    zero+=int(diff==0)
                    if not diff:
                        assert c==1
                    arith+=1
    scales=0
    for s,h,t in product(range(4,41),range(1,10),(13,27,51)):
        if h>s:
            continue
        v=Q(s,h)
        assert (t/v)**2*v*s**4==t**2*v*(s*h)**2
        for d in range(1,int(v)+1):
            assert (Q(t,d))**2*v*Q(s*h,d)**2==Q(t*t*(s*h)**2,d**4)*v
            assert v*Q(s*h,d)**4<=Q(s**4*(s*h)**2,d**4)
            scales+=1
    print('residue rows, integer rays, scale comparisons',arith,zero,scales)


def finite():
    modes()
    large()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(525,'LargeDivisorsOnPrimitiveRays')
