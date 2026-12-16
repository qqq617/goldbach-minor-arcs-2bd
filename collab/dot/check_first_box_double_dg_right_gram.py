"""Exact coefficient normalization and near-match coordinates for the fixed-right-pair Gram."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def kl2(p,c):
    T=[F(0)]*p
    for v in range(1,p):
        T[(v+c*pow(v,-1,p))%p] += 1
    return T


def corr(p,c,cp,j,primitive):
    q0=F(1,p-1) if primitive else F(0)
    ans=[F(0)]*p
    for w in range(p):
        wp=(w-j)%p
        a=kl2(p,c*pow(w,-1,p)%p) if w else [q0]+[F(0)]*(p-1)
        b=kl2(p,cp*pow(wp,-1,p)%p) if wp else [q0]+[F(0)]*(p-1)
        for x,y in product(range(p),repeat=2):
            ans[(x-y)%p]+=a[x]*b[y]
    return [a-ans[-1] for a in ans[:-1]]


def complete_correlations():
    count=0
    for p in (3,5,7,11):
        for c,cp,j in product(range(1,p),range(1,p),range(p)):
            old=corr(p,c,cp,j,False)
            new=corr(p,c,cp,j,True)
            if j==0:
                assert old==[p*p*int(c==cp)-p-1]+[0]*(p-2)
                assert new[0]-old[0]==F(1,(p-1)**2)
                assert new[1:]==old[1:]
            else:
                q0=F(1,p-1)
                a=kl2(p,c*pow(j,-1,p)%p)
                b=kl2(p,cp*pow(-j,-1,p)%p)
                cross=[q0*(a[x]+b[-x]) for x in range(p)]
                assert [n-o for n,o in zip(new,old)]==[a-cross[-1] for a in cross[:-1]]
            count+=1
    return count


def dist(x):
    x %= 1
    return min(x,1-x)


def near_coordinates():
    count=0
    for s,t in ((29,31),(37,41)):
        B=s*t
        X=3*B
        for d,dp,g,gp in product((11,13),(11,13),(2,3),(2,3)):
            for v,vp in product(range(1,d),range(1,dp)):
                th=F(v*pow(B,-1,d)%d,d)+F(pow(B,-1,g),g)
                thp=F(vp*pow(B,-1,dp)%dp,dp)+F(pow(B,-1,gp),gp)
                assert (B*th-F(v,d)-F(1,g))%1==0
                for p,q in ((s,t),(t,s)):
                    for j in range(0,B,p):
                        if dist(th-thp+F(j,B))<=F(1,X):
                            assert dist(q*(th-thp))<=F(q,X)
                        count+=1
    return count


def corners():
    out=[]
    for z,s,q in product(map(F,(".28995",".29005")),
                         map(F,(".29989",".300185")),
                         map(F,(".5624",".5625"))):
        h=z+s+q-1
        f=z+s-q
        assert s+f<2*z
        assert z<s
        assert z>2*f
        assert F(".032")>f
        out.append((2*h+f/2+s-z/2,2*h+(f+z+s)/2))
    m=tuple(max(x) for x in zip(*out))
    assert m==tuple(map(F,(".4744975",".614455")))
    return tuple(map(float,m))


if __name__=="__main__":
    print(complete_correlations(),"local correlation cases with exact subtractions")
    print(near_coordinates(),"right-shift coordinates")
    print(corners(),"outer exponents")
