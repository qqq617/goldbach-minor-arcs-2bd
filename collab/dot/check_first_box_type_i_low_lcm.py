#!/usr/bin/env python3
"""True low-lcm masks, single-digit frame and common-base obstruction."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
def divs(n):return [d for d in range(1,n+1) if n%d==0]
def mob(n):
    v=1
    for p in range(2,n+1):
        if n%p==0:
            n//=p
            if n%p==0:return 0
            v=-v
    return v
def finite():
    count=0
    for L in (3,6,9,15,24,60,93):
        c={d:sum(mob(j) for j in range(1,L//d+1)) for d in range(1,L+1)}
        for hs in product(range(1,9),repeat=4):
            v=lcm(*hs)
            assert sum(c[d] for d in range(v,L+1,v))==int(v<=L)
            count+=1
    # Rational direction in the fixed-h F0 table has bounded divisor multiplicity.
    mul=0
    for h,q in product((1,2,3,5,7),(3,5,7,11)):
        if gcd(h,q)>1:continue
        for s,t in product(range(10,31),repeat=2):
            if s==t or gcd(s*t,q)!=1 or (s-t)%q:continue
            r=F(h,q)*(F(1,s)-F(1,t))
            r0=r*q/h
            a,b=r0.numerator,r0.denominator
            assert (a*s-b)*(a*t+b)==-b*b
            mul+=1
    return count,mul
def powers():
    names=("full first","full second","u nonconstant","u constant",
           "Q offdiag first","Q offdiag second","Qzero","offset zero-slot",
           "E and Q diagonal","open-all base complementable threshold")
    out={k:F(-2) for k in names}
    for q,n,p,w,B,D_rho in product(map(F,(".5624",".5625")),map(F,(".28995",".29005")),
                   map(F,(".262265",".26306")),map(F,("0",".00155")),
                   map(F,("0",".110")),map(F,("0",".0031"))):
        sigma=q-p;f=n-p;h=2*q+n-p-1
        A=F(".260")
        relative=(f-2*h, sigma+w-n-p-h+F(".0031"),
            sigma-p-2*h,sigma-n-2*h,
            n+w+B-p-sigma-2*h+F(".0031"),
            sigma+2*w-n-p-h+F(".0031"),
            4*(B+D_rho)-2*sigma-2*h,
            -sigma-2*h+3*(B+D_rho),-2*h)
        for k,b in zip(names,relative):
            out[k]=max(out[k],h-(sigma+f)/2-2*w+(A+b)/2)
        out[names[-1]]=max(out[names[-1]],n/2+h-sigma/2+B/2+F(".0031"))
    assert max(v for k,v in out.items() if k!=names[-1])<0
    assert out[names[-1]]<F(".260")
    return out
if __name__=="__main__":
    print("Exact lcm masks and fixed-h rational pair incidences:",finite())
    print("Normalized W extrema (last entry is lcm threshold):",{k:float(v) for k,v in powers().items()})
