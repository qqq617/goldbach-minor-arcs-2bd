"""Exact recovery and modulus locking for products of reduced physical rows."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def row(d,G,N):
    return [(g,d+g*l) for g in range(G,2*G) for l in range(0,2*N//G+1)
            if N <= d+g*l <= 2*N]


def product_rows():
    count=0
    for d,dp,G,N in ((29,31,3,27),(43,47,4,40),(61,67,5,59)):
        X,Y=row(d,G,N),row(dp,G,N)
        counts=Counter()
        recovered=Counter()
        by_uv=[]
        for (g1,u1),(g2,u2) in product(X,Y):
            e1,e2=gcd(g1,u2),gcd(g2,u1)
            a1,a2,b1,b2=g1//e1,g2//e2,u1//e2,u2//e1
            R=F(g1*g2,u1*u2)
            assert (a1*a2,b1*b2)==(R.numerator,R.denominator)
            assert gcd(b1,g1)==gcd(b2,g2)==1
            assert (e2*b1-d)%g1==(e1*b2-dp)%g2==0
            assert gcd(e1,g2)==gcd(e2,g1)==1
            assert e2 % g1 == d*pow(b1,-1,g1)%g1
            assert e1 % g2 == dp*pow(b2,-1,g2)%g2
            recovered[(R,a1,b1,e1,e2)]+=1
            counts[R]+=1
            if len(by_uv)<200: by_uv.append((g1*g2,u1*u2))
            count+=1
        assert max(recovered.values())==1
        for B in (13*17,19*23,29*31,41*43):
            for (m,n),(r,s) in product(by_uv,repeat=2):
                if gcd(n*s,B)!=1: continue
                lhs = (m*pow(n,-1,B)-r*pow(s,-1,B))%B==0
                assert lhs == ((m*s-r*n)%B==0)
    return count


def corners():
    r=F(".303")
    out=[]
    for z,s,q in product(map(F,(".28995",".29005")),
                         map(F,(".29989",".300185")),
                         map(F,(".5624",".5625"))):
        h=z+s+q-1
        f=z+s-q
        P=z+3*s+h-r
        assert 2*f<z
        assert P>3*z
        out.append((2*z-2*s,s-z,(P-3*z)/4))
    c=tuple(max(x) for x in zip(*out))
    assert c[0]==F("-.01968") and c[1]==F(".010235")
    return tuple(map(float,c))


if __name__=="__main__": print(product_rows(),"physical product labels;",corners(),"modular collision, Plancherel, and short-spectrum exponents")
