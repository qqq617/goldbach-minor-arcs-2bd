"""Checks the whole-a primitive regroup, not a signed bound."""
from fractions import Fraction as Q
from math import gcd
from itertools import product
from collections import Counter


def mu(n):
    out=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            out=-out
            if n%p==0:
                return 0
        p+=1
    return -out if n>1 else out


def check():
    counts=Counter()
    q=17
    right=(3,5,7)
    P=3*5*7
    for f in (1,2,11,13,22,26,121,143,286,3146):
        assert gcd(f,q*P)==1
        ds=[c for c in range(1,f+1) if f%c==0]
        multiplicity=Counter()
        # The common ratio support is intentionally independent of c.
        for c in ds:
            for r in range(-c,c+1):
                uv=Q(r,c)
                multiplicity[uv]+=mu(f//c)
                v=uv.denominator
                u=uv.numerator
                for xi,G in product((-2,-1,1,2),(0,1,2,3)):
                    assert gcd(xi,q)==1
                    assert ((r+c*xi*G)%P==0)==((u+v*xi*G)%P==0)
                    assert (r*pow(c*xi,-1,q)-u*pow(v*xi,-1,q))%q==0
                    counts["phase_records"]+=1
        for uv,w in multiplicity.items():
            assert w==int(uv.denominator==f)
            counts["ratio_records"]+=1
            counts["zero_ratio"]+=uv==0
            if w and f>1:
                for xi in (-3,-1,1,3):
                    for y in range(-8,9):
                        assert uv.numerator+f*xi*y!=0
                        counts["primitive_nonzero"]+=1
    return counts


if __name__=="__main__":
    print(check())
