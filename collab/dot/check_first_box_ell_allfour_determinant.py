#!/usr/bin/env python3
"""Exact four-slot determinant, weighted level multiplicity and exponents."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def inv(a,n): return pow(a,-1,n)
def corner():
    box=[(".28995",".29005"),(".29989",".300185"),(".5624",".5625")]
    C=list(product(*(list(map(F,R)) for R in box)))
    def ex(z,s,q):
        k=z+s+q-1; f=z+s-q; p=q-s; y=F("1.1748")
        return (y+2*k-2*z-3*s,2*k-z-2*s,k-p,
                F(".10")+f+y+k-1-2*z-s,p+y,p+2*z+3*s)
    got=[max(ex(*i)[k] for i in C) for k in range(6)]
    assert got==list(map(F,("-.000090","-.584950","-.109580",
                           "-.425015","1.437410","1.742970")))
    print("exact corners:",*[float(x) for x in got])

def check():
    signatures=orbits=quadratics=smallend=0
    for j,k in ((20,1),(24,2),(45,3),(56,8),(90,90),(105,15)):
        q=j//k
        A=next(a for a in (3,17,19) if gcd(a,j)==1)
        primes=[r for r in (7,11,13,17,19,23) if gcd(r,j)==1]
        units=[x for x in range(j) if gcd(x,j)==1]
        for r,rp,s,sp in product(primes,repeat=4):
            if len({r,rp,s,sp})<4:continue
            for x,h,ell in product(units[::3],range(-3,4),range(min(k,4))):
                xp=(x+h+ell*q)%j
                if gcd(xp,j)>1:continue
                Z=A*inv(r*x,j)%j
                YZ=A*inv(s*xp,j)%j
                z2=A*inv(rp*x,j)%j
                yp2=A*inv(sp*xp,j)%j
                X=r*Z; Y=s*YZ
                D=A*(X-Y)-h*X*Y
                assert D%q==0 and X and Y
                assert sum((x+h+a*q-xp)%j==0 for a in range(k))==1
                assert (h*X+A)*(h*Y-A)==-A*A-h*D
                D1=X-rp*z2; D2=Y-sp*yp2
                assert D1%j==D2%j==0 and rp*z2 and sp*yp2
                if h==0:
                    assert D%A==0
                    if D==0:
                        assert X==Y and X%(r*s)==0 and ell==0
                if h and D==0:
                    assert (h*X+A)*(h*Y-A)==-A*A
                signatures+=1; orbits+=1; quadratics+=1
    for C,q in product(range(1,75),range(1,149)):
        # Actual endpoint-inclusive level interval, exact weights.
        ks=[k for k in range(1,2*C+1) if C<=q*k<=2*C]
        assert sum((F(1,k) for k in ks),F(0))<=2
        smallend+=1
    print("four-slot signatures, unique orbits, factors, weighted level endpoints:",
          signatures,orbits,quadratics,smallend)
if __name__=="__main__":
    corner()
    check()
