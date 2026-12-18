#!/usr/bin/env python3
"""Exact one-shared masks, short difference multiplicities, and corner checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(a,n): return pow(a,-1,n)
def corners():
    C=list(product(*(list(map(F,R)) for R in [
       (".28995",".29005"),(".29989",".300185"),(".5624",".5625")])))
    def ep(z,s,q):
        k=z+s+q-1
        return [3*k/2-s, 2*k-z-s, k-(q-s)]
    got=[max(ep(*p)[i] for p in C) for i in range(3)]
    assert got==list(map(F,("-.0710825","-.284765","-.109580")))
    print("exact corners:",*[float(t) for t in got])

def finite():
    placements=diff=physical=0
    for r,s,t,u in product(range(5),repeat=4):
        if r==s or t==u: continue
        left=(r,s); right=(t,u)
        single=0
        for i,j in product(range(2),repeat=2):
            coarse=int(left[i]==right[j])
            subtract=coarse*int(left[1-i]==right[1-j])
            single+=coarse-subtract
        assert single==int(len(set(left)&set(right))==1)
        placements+=1
    for eta in range(3,13):
        for delta in range(1,8):
            I=[h for h in range(-eta,eta+1) if h%delta==0]
            D=Counter(hp-h for h,hp in product(I,repeat=2))
            assert sum(D.values())==len(I)**2
            for al, mult in D.items():
                assert abs(al)<=2*eta and al%delta==0 and mult<=len(I)
                diff+=1
    for d,p in ((5,9),(7,8),(11,12),(7,25)):
        j=d*p
        A=next(a for a in (3,13,17,19) if gcd(a,j)==1)
        for r in (7,11,13,19,23):
            if gcd(r,j)>1: continue
            for x,al in product(range(j),range(-6,7)):
                # Only the two shifted physical coordinates are unit-padded.
                if gcd(x,j)>1 or gcd(x+al,j)>1: continue
                z=A*inv(r*x,j)%j
                zp=A*inv(r*(x+al),j)%j
                D=A*(z-zp)-r*al*z*zp
                assert D%j==0 and z and zp
                if not D and al:
                    assert (r*al*z+A)*(r*al*zp-A)==-A*A
                if not D and not al: assert z==zp
                physical+=1
    print("finite placements, differences, physical locks:",placements,diff,physical)
if __name__=="__main__":
    corners()
    finite()
