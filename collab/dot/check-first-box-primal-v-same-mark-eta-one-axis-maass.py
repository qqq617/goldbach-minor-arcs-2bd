#!/usr/bin/env python3
"""Arithmetic checks only; oldpacket and spectral inputs are cited in the note."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def divisors(n):
    out=set()
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            out.update((d,n//d))
    return sorted(out)


def check_levels():
    marked=(3,5,7,11)
    cnt=squares=0
    for b in marked:
        s=3*5*7*11//b
        for d0 in divisors(s):
            L=b*s*d0
            assert L%b==0 and L%(b*b)!=0
            assert gcd(13*17,L)==1
            squares+=int(any(L%(p*p)==0 for p in marked))
            for C0 in divisors(L):
                if C0==L:
                    continue
                D0=L//C0
                for J in (1,13,19,13*17,17*17):
                    assert gcd(J,L)==1
                    assert [D for D in divisors(D0) if J%D==0]==[1]
                    assert all(gcd(J//a,L)==1 for a in divisors(gcd(J,13*17)))
                    assert F(C0,L)*(1+F(J,C0))==F(C0+J,L)
                    cnt+=1
    return cnt,squares


def check_corners():
    R=lambda v:F(v,1000000)
    out=[]
    for z in product((149950,150050),(259950,260050),(199815,200060),
                     (499950,500000),(62450,62500)):
        x,y,d,pi,eta=map(R,z)
        a=R(18000)
        n=x+y
        h=n+d+pi+eta-1
        f=n+d-pi-eta
        V=pi-d
        K=V+3*d-n
        Y=h+2*d-eta
        theta=F(7,64)
        base=(a+eta)/2+h+d+(V+f)/2-3*n/2
        assert K>2*d and Y<3*d
        assert (f-a)<2*d and h<2*d
        out.append((base+theta-d/2,
                    (2*d-K)*(F(1,2)-theta)+(f-a)*theta,
                    (eta-h)/2+(2*d-eta)*theta,
                    Y-3*d))
    maxima=tuple(max(a) for a in zip(*out))
    assert maxima==(R(-19035),F("-0.03184265625"),
                    F("-0.0179534375"),R(-89900))
    return len(out),tuple(float(t) for t in maxima)


if __name__=="__main__":
    print("proper-layer unit lift cells and IE levels with squares:",check_levels())
    print("old/square-axis, K minimum, Y minimum, L_n/D³:",check_corners())
