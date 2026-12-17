#!/usr/bin/env python3
"""Exact arithmetic checks for the smooth short-left Type I determinant band."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def row_crt():
    count = exceptional = 0
    for u,r,ell,delta,rho,a in product((11,17,29),(4,6,8,9,15,16,20),
                                      (1,2,3,4,5,6),(1,2),(1,2),(1,3,5)):
        if gcd(u,r*ell*delta*rho*a)>1:
            continue
        xu = -a*pow(ell*delta*rho,-1,u)
        dens = [(s,t) for s,t in product(range(2,9),repeat=2) if gcd(s*t,u*r)==1]
        for s,t in dens[::3]:
            iz = gcd(s,t)
            q = s*t//iz
            for k in (-u-1,-u,-1,1,u,u+1):
                if gcd(r*k,q)>1:   # choose an exactly reduced rational difference
                    continue
                d = r*k
                delta_rational = F(d,q)
                assert delta_rational.numerator == d
                lhs = xu * d * pow(r*q,-1,u) % u
                rhs = -a * k * pow(ell*delta*rho*q,-1,u) % u
                assert lhs == rhs
                assert (lhs==0) == (k%u==0)
                exceptional += (lhs==0)
                count += 1
    return count,exceptional


def spacing():
    pairs = sorted(set(F(h,s)-F(k,t)
                       for s,t in product(range(6,13),repeat=2)
                       for h,k in product((-3,-2,-1,1,2,3),repeat=2)))
    for p,q in zip(pairs,pairs[1:]):
        assert q-p >= F(1,12**4)
    bands=0
    for p in pairs:
        for r in (2,7,11,17):
            delta = F(r*3,12**4)
            near = [q for q in pairs if abs(p-q)<=delta]
            assert len(near)<=1+2*delta*12**4
            bands += 1
    return len(pairs),bands

def shared_gcd():
    count=0
    for q,g in product(range(1,201),range(1,51)):
        big_divs=[d for d in range(g,q+1) if q%d==0]
        actual={t for t in range(1,201) if gcd(q,t)>=g}
        union={t for d in big_divs for t in range(d,201,d)}
        assert actual == union
        assert len(actual)<=sum(200//d for d in big_divs)
        count+=1
    return count

def corners():
    maxima = [F(-1)]*6
    thresholds = []
    corners = 0
    for q,n,p,wratio in product(map(F,(".5624",".5625")),map(F,(".28995",".29005")),
                               map(F,(".262265",".26306")),(0,1)):
        sigma,f,h = q-p,n-p,2*q+n-p-1
        w = wratio*f
        target = h-(sigma+f)/2-2*w
        maxima[0]=max(maxima[0],target+(F(".136")+n/2-p)/2)
        maxima[1]=max(maxima[1],target+(F(".136")-n)/2)
        maxima[2]=max(maxima[2],target+(F(".136")+4*w+n/2-p)/2)
        maxima[3]=max(maxima[3],target+(sigma+2*h+w-F(".470")+n/2-p)/2)
        maxima[4]=max(maxima[4],target+(sigma+2*h+w-F(".470")-n)/2)
        maxima[5]=max(maxima[5],target+(sigma+2*h+w-F(".585"))/2)
        thresholds.append(2-3*q-3*n/2+p)
        corners+=1
    assert maxima == [F("-.001845"),F("-.08825"),F("-.001845"),F("-.0019425"),
                      F("-.0883475"),F("-.0008225")]
    assert min(thresholds)==F(".13969")
    return corners,tuple(maxima),min(thresholds)


if __name__ == "__main__":
    print("CRT / exceptional inverse phases:",row_crt())
    print("rational spacings / bands:",spacing())
    print("shared-product divisors:",shared_gcd())
    print("exact exponents:",corners())
