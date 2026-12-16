#!/usr/bin/env python3
"""Finite CRT progression, compact Fourier gap, and exact 47.18 IE budgets."""
from itertools import product
from fractions import Fraction
from math import gcd, prod


def progression_checks():
    outer = (101, 103, 107, 109, 11, 13)
    n = prod(outer)
    v, w, p, pp = 127, 131, 17, 19
    Q = v*w*p*pp
    Y = 1000
    B = 2
    frequencies = {(h*pp+k*p)%(p*pp) for h in range(1,p)
                   for k in range(1,pp)}
    assert len(frequencies)==(p-1)*(pp-1)
    assert min(min(t,p*pp-t) for t in frequencies)==1
    count=0
    zero_terms=0
    for cases in product((0,1,2), repeat=6):
        # 0: retained b; 1: omitted d, not in e; 2: omitted and in e.
        b=prod(P for P,k in zip(outer,cases) if k==0)
        d=n//b
        e=prod(P for P,k in zip(outer,cases) if k==2)
        assert d%e==0 and gcd(b,e)==1
        assert (b==1)==(B%b==0)
        missed=sum(k==1 for k in cases[:4])
        for a in (1,v,w,v*w):
            # m=a z with z≡B/a mod b and z≡0 mod e.
            z0=0 if b==1 else e*((B*pow(a*e,-1,b))%b)
            for j in (-1,0,1):
                z=z0+b*e*j
                assert (a*z)%b==B%b and z%e==0
                if a*z==0:
                    assert d==n
            T=Fraction(d*Q,Y*a*e)
            cutoff=Fraction(Y*a,v*w)
            assert (T>p*pp)==(Fraction(d,e)>cutoff)
            transformed={(f*a*b*e)%(p*pp) for f in frequencies}
            assert transformed==frequencies
            if T>p*pp:
                assert all(T*min(f,p*pp-f)>p*pp for f in transformed)
                zero_terms+=1
            else:
                if a==1:
                    raise AssertionError("both-long-mean sector did not vanish")
                if a in (v,w):
                    assert missed==0
                if a==v*w:
                    assert missed<=1
            count+=1
    return count,zero_terms


def independent_corners():
    rows=[]
    for y,pi,eta,d,j in product((266975,267177),(498325,498527),
                                (61649,61851),(211499,215501),(0,1965)):
        q=pi+eta
        sig=q-d-j
        h=y+sig+q-1000000
        rho=eta-j
        rows.append((rho+h-y,sig+h-2*y,sig-2*y,h-2*y,
                     sig-y-2*rho,h-y-2*rho,2*h-sig))
    maxima=tuple(max(r[k] for r in rows) for k in range(7))
    assert maxima==(-28892,-8839,-185071,-357718,-39631,-212480,3989)
    assert 39631-3989==35642
    return len(rows),maxima


if __name__=="__main__":
    print("CRT cases, zero cases:", *progression_checks())
    print("independent corners & maxima (millionths):", independent_corners())

