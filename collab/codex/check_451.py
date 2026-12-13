"""Exact zero-determinant multiplicities, inverse hits and two step sums."""
from itertools import product
from math import gcd
from functools import lru_cache
from fractions import Fraction as Q


@lru_cache(None)
def units(c):
    return [r for r in range(c) if gcd(r,c)==1]


def finite():
    rows=over=0
    for c,a,b,x,y in product(range(1,33),range(1,10),range(1,10),range(1,8),range(1,8)):
        if gcd(a,b)>1:continue
        g=gcd(c,x,y)
        left=sum((u*(a*x)-b*x)%c==(u*(a*y)-b*y)%c==0 for u in units(c))
        right=0
        if gcd(a*b,c//g)==1:
            assert len(units(c))%len(units(c//g))==0
            right=len(units(c))//len(units(c//g))
        assert left==right and left<=g
        rows+=1
        over+=left>1
    print('rank-one multiplicities',rows,'multiple',over)
    hits=exceptional=0
    for p,v,R,k in ((35,3,9,2),(15,2,7,3),(6,5,5,-4),(12,1,8,6)):
        for H,m,j in product(range(1,28),range(1,12),range(1,14)):
            t=k*m*j
            for r in range(-R,R+1):
                if gcd(v*r,p)!=1:continue
                a=(t*pow(v*r,-1,p))%p
                if 2*a>p:a-=p
                if abs(a)*H>p:continue
                z,rem=divmod(v*r*a-t,p)
                assert rem==0 and (p*z+t)%(v*r)==0
                assert abs(z*H*p+t*H)<=v*R*p
                if not p*z+t:
                    assert t%p==0
                    exceptional+=1
                hits+=1
    print('inverse hits',hits,'zero divisor',exceptional)
    assert exceptional>0
    for t,R in product([Q(0),Q(1,71),Q(1,6),Q(4,3),Q(27)],range(1,22)):
        total=sum(min(R,t*h)**2/Q(h*h) for h in range(1,257))
        assert total<=4*R*t


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(451,'ZeroDeterminantTwist')
