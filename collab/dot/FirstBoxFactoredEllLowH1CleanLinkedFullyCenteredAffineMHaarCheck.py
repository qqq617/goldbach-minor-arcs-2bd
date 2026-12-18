#!/usr/bin/env python3
"""Exact count/corner checks for the scoped prime-d affine M-Haar."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def ram(d,c):
    return d - 1 if c % d == 0 else -1

def mobius_subsets(primes):
    for bits in product((0,1),repeat=len(primes)):
        q=1
        for b,p in zip(bits,primes):
            if b: q*=p
        yield (-1)**sum(bits),q

def main():
    n_project=n_unit=n_floor=n_slope=0
    right=(13,17,19,23)
    M=13*17*19*23
    for d in (3,5,7,11):
        for c in range(-2*d,2*d+1):
            R=F(ram(d,c),d-1)
            for w0 in range(1,d):
                ex=[(-c*w0*pow(m,-1,d))%d for m in range(1,d)]
                if c%d:
                    assert sorted(ex)==list(range(1,d))
                    assert R == -F(1,d-1)
                else:
                    assert ex == [0]*(d-1) and R == 1
                n_project+=1
        assert sum((F(ram(d,c),d-1) for c in range(d)), F(0)) == 0
        # R(c)=sum_{a != 0} e_d(a*c)/(d-1); orthogonality at zero is literal.
        for c in range(-240,241):
            assert sum(s for s,g in mobius_subsets(right) if c%g==0)==int(gcd(c,M)==1)
            for j in range(-6,7):
                if gcd(c,M)==1:
                    for p in right:
                        a=j*c
                        assert (a*pow(c,-1,p))%p==j%p
                        n_slope+=1
            n_unit+=1
        for g in [1]+[q for _,q in mobius_subsets(right) if q>1]:
            assert gcd(g,d)==1
            for Y in (F(1,13), F(4,7), F(1), F(13), F(97), F(3355)):
                M0=int(Y/g)
                # On the exact signed nonzero line the multiples have no +1.
                v=(2*(M0-M0//d))*F(1,d-1)+2*(M0//d)
                assert v <= 4*Y/(d*g)
                n_floor+=1

    tags={'s':("0.29989","0.300185"),
          'n':("0.28995","0.29005"),
          'q':("0.5624","0.5625"),
          'B':("0.2899","0.2903"),
          'h':("0","0.0085"),
          'b':("0","0.0054"),
          'g':("0","0.00275")}
    peaks={}
    for sc,n,q,B,h,b,g in product(*(tuple(map(F,v)) for v in tags.values())):
        for K in (sc/2,n+q+sc-1):
            W=n-g; L=sc-K; U=b+2*sc-B; X=K+U-h; E=h+3*sc-U; D=4*sc-E
            assert D == sc+X-K
            assert D-2*sc>=F(".00109")
            assert X-W>=F(".160875")
            assert X-W-sc<0
            ref=sc-b-2*g-B+(L-h)/2
            raw=(K+D-W-sc-X,4*K-2*X,4*K-W-X-sc,-W-X)
            assert raw[0]==-W
            assert raw[2]<=raw[1] and raw[3]<=raw[0]
            for tag,v in zip(('nonintegral','integer zero restore','integer g>1','integer high'),raw):
                v=ref+v/2
                peaks[tag]=max(peaks.get(tag,v),v)
    assert peaks['nonintegral']==F('-.05964375')
    assert peaks['integer zero restore']==F('-.069475')
    assert all(v < F('-.0054') for v in peaks.values())
    print('checks',n_project,n_unit,n_floor,n_slope)
    print({k: str(v) for k,v in peaks.items()})

if __name__=='__main__': main()
