#!/usr/bin/env python3
"""Unitized gamma-zero stage, small denominator peaks, exact corner checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def divs(n):return [d for d in range(1,n+1) if n%d==0]
def mob(n):
    v=1
    for p in range(2,n+1):
        if n%p==0:
            n//=p
            if n%p==0:return 0
            v=-v
    return v
def fin():
    n=pts=0
    for u,B in ((7,15),(11,45),(13,27),(7,25)):
        U=u*B
        for s,h in product([s for s in range(1,20) if gcd(s,U)==1],
                           [h for h in range(-14,15) if h],):
            assert sum(mob(a) for a in divs(B) if h%a==0)==int(gcd(h,B)==1)
            for a in divs(gcd(B,abs(h))):
                for X in (1,2,13):
                    if gcd(X,U)>1: continue
                    xp=X*inv(s,U)
                    assert (xp*h-U//(U//a)*(X*inv(s,U//a)*(h//a)))%U==0
                    n+=1
        for a in divs(B):
            N=U//a
            for L,H in ((2,7),(3,13),(5,5)):
                tcap=N//H
                actual={s*t%N for s in range(1,L+1) for t in range(-tcap,tcap+1)
                        if gcd(s*t,N)==1}
                assert len(actual)<=2*L*tcap
                pts+=1
    return n,pts
def inv(a,n):return pow(a,-1,n)
def powcheck():
    out=[F(-2)]*4
    for q,n,p,w,B in product(map(F,(".5624",".5625")),map(F,(".28995",".29005")),
                              map(F,(".262265",".26306")),map(F,("0",".00155")),
                              map(F,("0",".110"))):
        sig,f,h=q-p,n-p,2*q+n-p-1
        loc=(F(3,2)*h-sig-2*w,
             h-sig+F(".110")-F(3,2)*w,
             h/2-n/2-sig/4+B/4+F(3,4)*w,
             (n+h)/2-F(5,4)*sig+F(5,4)*B+F(3,4)*w)
        out=[max(a,b) for a,b in zip(out,loc)]
    assert max(out)<0
    return out
if __name__=="__main__":
    print("Spectator unitization and short product checks:",fin())
    print("True offset and weighted restoring-error corner maxima:",tuple(map(float,powcheck())))
