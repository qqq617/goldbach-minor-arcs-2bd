#!/usr/bin/env python3
"""Exact phase/sign/endpoint and exponent checks for affine integral slopes."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def main():
    rr=(17,19,23,29)
    M=17*19*23*29
    n_phase=n_read=n_nonzero=n_endpoint=0
    for d,p in product((3,5,7,11,13),rr):
        M1=M//p
        z=5
        for z in (1,2,5,7):
            if gcd(d,z)!=1: continue
            alpha=31
            for v in range(-20,21):
                if not v: continue
                for nu in range(-2*d,2*d+1):
                    assert (-p*v*alpha*nu*pow(z*M,-1,d))%d==(-v*alpha*nu*pow(z*M1,-1,d))%d
                    n_phase+=1
                beta=(v*alpha*pow(z*M1,-1,d))%d
                for y in range(-2*d,2*d+1):
                    C=z*M1*y-alpha*v
                    assert (C%d==0)==(y%d==beta)
                    assert C!=0
                    n_read+=1
                    n_nonzero+=1
    for Y,g in product((F(1,17), F(3,5), F(1), F(4,3), F(45), F(1234)),(1,17,19,17*19,M)):
        # Signed nonzero integer counts contain no exceptional +1, even Y/g<1.
        assert 2*int(Y/g)<=2*Y/g
        n_endpoint+=1

    ts=((".29989",".300185"),(".28995",".29005"),(".5624",".5625"),
        (".2899",".2903"),("0",".0085"),("0",".0054"),("0",".00275"),
        ("0",".00275"))
    peaks={}
    for s,n,q,B,h,b,g,G in product(*(tuple(map(F,row)) for row in ts)):
        if G>g: continue
        for k in (s/2,n+q+s-1):
            x=k+b+2*s-B-h
            w=n-g
            D=s+x-k
            f=n+s-q
            assert x-w>=F(".160875")
            assert D-s+F(".0001")<3*s
            for J in (F(".01899"),f-G):
                assert 0<J<s
                ref=J-(f-G)+s-b-2*g-B+(s-k-h)/2
                raw=(4*k-2*x,4*k-x-s-J,4*k-x-2*s,-x)
                assert raw[2]<=raw[1]
                for label,r in zip(('c=0 restore','one prime','two or more','large j'),raw):
                    z=ref+r/2
                    peaks[label]=max(peaks.get(label,z),z)
    assert peaks['c=0 restore']==F('-.069475')
    assert peaks['one prime']==F('-.0060825')
    assert peaks['large j']==F('-.14495')
    assert max(peaks.values())<F('-.0054')
    print('checks',n_phase,n_read,n_nonzero,n_endpoint)
    print({k:str(v) for k,v in peaks.items()})
if __name__=='__main__': main()
