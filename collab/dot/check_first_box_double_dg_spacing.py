"""Exact small rational d/g phase spacings and near-collision divisibility."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def centered(z):
    r=z%1
    return r-1 if r>F(1,2) else r


def check():
    ds=[31,37,41,43]
    gs=[2,3,4,5]
    B=53*59
    X=5*B
    tab=[]
    for d,g in product(ds,gs):
        for v in range(1,d):
            theta=(F(v*pow(B,-1,d)%d,d)+F(pow(B,-1,g),g))%1
            tab.append((theta,d,g,v))
    assert len(set(z[0] for z in tab))==len(tab)
    hits=0
    for i,(th,d,g,v) in enumerate(tab):
        for thp,dp,gp,vp in tab[:i]:
            z=centered(th-thp)
            if abs(z)>F(1,X):
                continue
            assert z and g!=gp and d!=dp
            diff=F(pow(B,-1,g),g)-F(pow(B,-1,gp),gp)
            a,m=diff.numerator,diff.denominator
            Delta=z*m*d*dp
            assert Delta.denominator==1 and Delta
            assert int(Delta-a*d*dp)%m==0
            assert gcd(a*d,m)==1
            assert dp%m==int(Delta)*pow(a*d,-1,m)%m
            hits+=1
    assert hits
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        f=z+s-q
        assert 2*z-2*s<=-19680
        assert f<32000
    print(len(tab),"unit frequencies;",hits,"nontrivial close collisions; 8 corners")


if __name__=="__main__":
    check()

