"""Primitive lifts, descent by a common factor and the fourth moment scales."""
from math import gcd
from fractions import Fraction as Q
from itertools import product


def descent():
    P=[5,7,11,13,17,19,23]
    total=both=phases=0
    for c in range(2,142):
        seen=set()
        for x in range(c):
            b=gcd(c,x)
            d=c//b
            y=x//b
            assert gcd(d,y)==1
            assert (b,y) not in seen
            seen.add((b,y))
            total+=1
            for s in P:
                if gcd(c,s)>1:
                    both+=int(d%s!=0)
                    continue
                u=pow(s,-1,c)
                v=pow(s,-1,d)
                assert (u-v)%d==0 and x*u%c==b*(y*v%d)
                for j in range(4):
                    w=y+j*d
                    assert gcd(w,d)==1
                    assert (w*v*s-w)%d==0
                    assert (w*v*s+w*pow(d,-1,s)*d-w)%(s*d)==0
                    phases+=1
    assert both>0
    print('positions, deleted primes lost after reduction, reciprocity',total,both,phases)


def scales():
    cases=short=0
    for s,h,c in product((5,17,23,31),range(1,6),range(1,601)):
        if c>s**3:
            continue
        v=Q(s,h)
        d=s**4/(c*v)
        assert 1<=d<=s**4
        for t in [c,d]:
            assert t*s**2<=t*t*v+s**4
            assert v*(s*h)**2<=s**4
            assert c/d*(d*d*v+s**4)==s**4+c*c*v
            short+=int(t<s*h)
        assert s**4/(c*c*v)==Q(s**3*h,c*c)
        assert (s**4/(c*c*v)<=1)==(s**3*h<=c*c)
        cases+=1
    print('twin pairs, short sides',cases,short)


def finite():
    descent()
    scales()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(522,'PrimitiveClassesAndCommonFactors')
