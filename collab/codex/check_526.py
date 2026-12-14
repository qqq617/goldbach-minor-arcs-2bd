"""Change of coordinates on a prescribed divisor of a squarefree modulus."""
from check_524 import divisors,mu
from fractions import Fraction as Q
from math import gcd
from itertools import product


def split():
    tags=phases=primitives=0
    for s in [30,42,66,70,105,110,154,210,231]:
        for r in divisors(s)[1:-1]:
            m=s//r
            for c in range(1,19):
                if gcd(c,s)>1:
                    continue
                inv=pow(c,-1,s)
                for x in range(-28,29):
                    if gcd(c,x)>1:
                        continue
                    i=x*pow(c,-1,r)%r
                    assert (x-c*i)%r==0
                    y=(x-i*c)//r
                    assert (x*inv-i-r*y*pow(c,-1,m))%s==0
                    tags+=1
                    for a in divisors(r):
                        assert gcd(c,a*y)==1
                        primitives+=1
                        for h in [1,2,3]:
                            assert (a*h*x*inv-a*h*i-r*h*(a*y)*pow(c,-1,m))%s==0
                            phases+=1
            for h in range(1,28):
                z=sum(mu(a)*int(gcd(h//a,m)==1) for a in divisors(r) if h%a==0)
                assert z==int(gcd(h,s)==1)
    print('row splittings, primitive images, phases',tags,primitives,phases)


def costs():
    count=0
    for s,h,t in product([30,70,210,330],(1,3,5,7,11,19),(2,17,331)):
        v=Q(s,h)
        for r in divisors(s):
            if r<2 or r>v:
                continue
            for a,d in product(divisors(r),repeat=2):
                if a>h:
                    continue
                S=Q(s,r)
                H=Q(h,a)
                T=Q(t,d)
                assert H<=S and S/H==v*a/r
                cost=r*(T*T*S/H+S**4)*(S*H)**2
                assert cost==(T*T*v/a+Q(s**4,r**3*a*a))*Q(s*h,r)**2
                assert cost<=(t*t*v+s**4)*Q(s*h,d*r)**2
                count+=1
    print('rational volume inequalities',count)


def finite():
    split()
    costs()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(526,'ShortDivisorsReduceTheOrder')
