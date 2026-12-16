"""Toy CRT patterns for sparse inverse x with primitive constant subtraction."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def check():
    Q,d,s,t,g,A=5*7*11,5,7,11,2,13
    counts=Counter()
    for p in (d,s,t):
        for x,u,r,i,j in product(range(1,p),range(p),range(p),(0,1),(0,1)):
            v0=u*pow(g,-1,p)%p
            V=range(p) if i else (v0,)
            W=range(p) if j else (r,)
            m=sum(1 for v,w in product(V,W) if v*w*x%p==A%p)
            ave=F(m,p**(i+j))
            if not i and not j:
                assert ave==int((x*u*r-A*g)%p==0)
                counts["fixed_product"]+=1
            else:
                assert ave<=F(1,p)
                counts["free_coordinate"]+=1
            constant=F(1,p-1)
            assert constant<=F(2,p)
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        R,B=303000,554000
        h=z+s+q-1000000
        f=z+s-q
        assert f+B+R+2*h-z-3*s<=-400
        assert f+2*h-z-s<=-257030
    print(dict(counts),"exact local projection patterns; 8 corners")


if __name__=="__main__":
    check()

