"""Finite signed-r divisibility checks and exact corners for the longer lift."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def centered(x,m):
    return (x+m//2)%m-m//2


def check():
    A=30
    ss=(19,23,29,31,37,41)
    counts=Counter()
    for u,d,g in product((7,11),(13,17),(1,2,3)):
        if (u-d)%g or gcd(A*g,u*d)!=1:
            continue
        for r in range(-90,91):
            if gcd(r,d)!=1:
                continue
            ur=u*r
            assert ur and (A*g)%u
            common=A*g*pow(ur,-1,d)%d
            for s in ss:
                if gcd(ur,s)!=1:
                    continue
                y=centered(A*g*pow(ur,-1,d*s),d*s)
                j=(y-common)//d
                assert y==common+d*j
                val=A*g-ur*(common+d*j)
                assert val and val%s==0
                if abs(y)<3*d:
                    assert abs(j)<=4
                    counts["short_phase"]+=1
                if r<0:
                    counts["negative_r"]+=1
                if r>0:
                    for a in (-2,-1,1,2):
                        lhs=F(A*g*a*pow(d*s,-1,ur),ur)
                        rhs=F(-A*g*a*pow(ur,-1,d*s),d*s)+F(A*g*a,ur*d*s)
                        assert (lhs-rhs).denominator==1
                        counts["positive_reciprocities"]+=1
                counts["common_residue"]+=1
    R=309500
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        h=z+s+q-1000000
        assert h+R-2*s<=-137545
        assert z+R-2*s<=-230
        assert h+R-z-s<=-127605
        assert 2*h-z-F(q-s,4)+R-s<=-F(163375,4)
        assert z+2*s-R<=580920
        assert 2*z+2*h-3*s<=-14690
    print(dict(counts),"8 exact lift corners")


if __name__=="__main__":
    check()

