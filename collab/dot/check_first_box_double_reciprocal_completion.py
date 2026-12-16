"""Exact toy identities for double completion, local Gram and projectors."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def unit(m):
    return tuple(i for i in range(m) if gcd(i,m)==1)


def reduced(poly,p):
    last=poly[p-1]
    return tuple(poly[i]-last for i in range(p-1))


def rank3(h,n,z,p):
    return Counter((h*u+n*r+z*pow(u*r,-1,p))%p
        for u,r in product(unit(p),repeat=2))


def gram(h,b,c,p):
    return Counter((h*(u-v)+x*(b*pow(u,-1,p)-c*pow(v,-1,p)))%p
        for x,u,v in product(range(p),unit(p),unit(p)))


def check():
    counts=Counter()
    d,s,t,A=5,7,11,13
    Q=d*s*t
    B=s*t
    for g,h,n,k in product((1,2,3,4),(0,1,d,s,t,d*s),(0,1,d,s),(4,10,13)):
        assert gcd(g,Q)==1
        real=F(h*d,g*Q)-F(h*d*pow(g,-1,Q),Q)
        external=F(0) if g==1 else F(h*pow(B,-1,g),g)
        assert (real-external).denominator==1
        counts["external_reciprocities"]+=1
        for l,r in product((-4,-3,-2,-1,0,1,2,3,4,5),(1,2,3,4,6,8,9,17)):
            u=(d+l*g)%Q
            if gcd(u*r,Q)!=1:
                continue
            v=u*pow(g,-1,Q)%Q
            lhs=(h*l+n*r-A*g*k*pow(u*r,-1,Q))%Q
            rhs=(h*v+n*r-A*k*pow(v*r,-1,Q)-h*d*pow(g,-1,Q))%Q
            assert lhs==rhs
            counts["g_free_exponents"]+=1
    for p in (d,s,t):
        for n,z in product(range(p),range(1,p)):
            expected=1 if n else -(p-1)
            assert reduced(rank3(0,n,z,p),p)==(expected,)+(0,)*(p-2)
            assert reduced(rank3(n,0,z,p),p)==(expected,)+(0,)*(p-2)
            counts["degenerate_rank3"]+=2
        for h,b,c in product((1,2),range(1,p),range(1,p)):
            expected=p*(p-1) if b==c else -p
            assert reduced(gram(h,b,c,p),p)==(expected,)+(0,)*(p-2)
            counts["rank2_gram"]+=1
        for z,r in product(range(p),unit(p)):
            one=Counter((z*pow(u*r,-1,p))%p for u in unit(p))
            both=rank3(0,0,z,p)
            expected=(p-1) if z==0 else -1
            assert reduced(one,p)==(expected,)+(0,)*(p-2)
            assert reduced(both,p)==((p-1)*expected,)+(0,)*(p-2)
            counts["d_projection"]+=2
    R=309500
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        f,h=z+s-q,z+s+q-1000000
        assert f+2*h-z-s<=-257030
        assert f+F(h+R,2)-s<=-F(82565,2)
        assert f+F(z+h,2)-s<=-F(102015,2)
        assert 2*h-z-F(q-s,4)+R-s<=-F(163375,4)
    print(dict(counts),"8 exact double-completion corners")


if __name__=="__main__":
    check()

