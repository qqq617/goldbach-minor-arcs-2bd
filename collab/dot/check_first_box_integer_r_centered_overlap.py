"""Composite-grid and covariance class audit; no analytic bulk estimate."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def grids():
    n=0
    for u in (7,11,13,17):
        for r,s in product(range(19,50),(53,59,61)):
            if gcd(u,r)>1 or gcd(r,u*s)>1:
                continue
            # Complete x_r is a full grid even when r is composite; target
            # y != 0 not (y,r)=1. Removing zero deletes exactly one point.
            vals=[y*pow(u*s,-1,r)%r for y in range(r)]
            assert len(set(vals))==r and vals[0]==0
            assert all(1<=v<r for v in vals[1:])
            rs=list(range(3*u,9*u))
            h=Counter(r%u for r in rs if gcd(r,u)==1)
            assert len(set(h.values()))==1
            n+=1
    return n


def common_gcd():
    checked=0
    for R,L in ((40,18),(96,41),(118,57)):
        for n in range(R,2*R):
            divs=[d for d in range(L,n+1) if n%d==0]
            for d in divs:
                assert sum(m%d==0 for m in range(R,2*R))<=1+R//d
            for m in range(R,2*R):
                if gcd(n,m)>=L:
                    assert any(m%d==0 for d in divs)
                    checked+=1
    return checked


def mobius(n):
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


def exact_gcd_cover():
    counts=0
    for Y,R in ((5,15),(13,27),(20,46)):
        gam={m:sum(mobius(m//j) for j in range(Y,m+1) if m%j==0)
             for m in range(1,2*R)}
        for r,rp in product(range(R,2*R),repeat=2):
            ms=[m for m in range(1,2*R) if r%m==rp%m==0]
            assert sum(gam[m] for m in ms)==int(gcd(r,rp)>=Y)
            for m in ms:
                assert abs(gam[m])<=sum(m%d==0 for d in range(1,m+1))
            counts+=1
    return counts


def margins():
    out=[]
    for z,s,v in product(map(F,(".28995",".29005")),
                         map(F,(".29989",".300185")),
                         map(F,(".5624",".5625"))):
        f=z+s-v
        h=z+s+v-1
        first=(s-z-f)/2
        second=(s-z+s-2*h-f)/2
        third=second+F(".005")
        raw_bulk=F(".015")/2-f/2
        axis=-h-f/2
        out.append((first,second,third,raw_bulk,axis))
    got=tuple(map(max,zip(*out)))
    assert got[:4]==(F("-.0087"),F("-.011045"),F("-.006045"),F("-.00617"))
    return tuple(map(float,got))


if __name__=="__main__":
    print(grids(),"composite right grids;",common_gcd(),"large gcd pairs;",exact_gcd_cover(),"exact signed gcd decompositions;",
          margins(),"≥2 overlaps / one overlap+samed r / large gcd / bulk target / axis")
