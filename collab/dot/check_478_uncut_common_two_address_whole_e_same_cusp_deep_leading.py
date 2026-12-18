#!/usr/bin/env python3
"""Second exact-cusp transport and weighted exceptional endpoint checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd


phase_cases=0
for P,D in ((43*47,53*59),(61*71,37*67),(113*127,97*131)):
    for sign,k,nu in product((-1,1),(-13,-7,-1,1,2,6,11),(-23,-3,1,11,57)):
        assert gcd(k,P)==gcd(D,P)==1
        num=(-sign*pow(k,-1,P))%P
        d=pow(D*num,-1,P)
        b=(D*num*d-1)//P
        assert D*num*d-P*b==1
        f1=F(-d*nu,P)
        f2=F(sign*k*pow(D,-1,P)*nu,P)
        assert (f1-f2).denominator==1
        # Explicit original conjugate-first transport.
        cnum=(-num)%P
        cd=pow(D*cnum,-1,P)
        assert F((cd+d)*nu,P).denominator==1
        phase_cases+=1

rows=[]
for s,g in product([147645,147655],[27200,28250]):
    Dexp=2*s
    Lexp=4*s
    Nexp=Lexp-g
    Amp2=Nexp-g
    assert 2*Nexp-Lexp==Amp2   # TV contribution to the squared norm
    Iexp=2*s                    # common rational P bounds I_N
    Yexp=Lexp-Nexp+Amp2-Iexp
    assert Yexp==Dexp-g and Yexp>=267040
    for x in (-116000,-149000,-1000000):
        theta=F(7,64)
        regular=F(7*s-1000000-g,2)+theta*1000000+x
        weighted=regular+theta*max(0,-2*x-Yexp)
        fallback=regular-2*theta*x
        out=128*(F(weighted,2)+1492)
        old=128*(F(fallback,2)+1492)
        assert out.denominator==1 and old.denominator==1
        rows.append((x,out,old))
assert max(z for x,z,_ in rows if x==-116000)==-28704
assert max(z for x,_,z in rows if x==-149000)==-54704
assert all(y<0 for _,y,_ in rows)
print(phase_cases,"canonical phase orientations;",len(rows),"exact weighted corners;",
      "weighted",max(y for _,y,_ in rows),"/128000000; fallback", -54704,"/128000000")
