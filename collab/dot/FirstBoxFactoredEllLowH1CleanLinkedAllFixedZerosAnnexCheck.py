#!/usr/bin/env python3
"""Exact corners for the coherent two-zero and whole three-zero cases."""
from itertools import product,combinations
from fractions import Fraction as F
from math import prod,gcd

ar=0
pp=(7,11,13,17)
for zero in combinations(pp,2):
    P=prod(p for p in pp if p not in zero); Q=prod(zero)
    for s in (1,*pp):
        P0=P//gcd(P,s)
        free=s if P%s==0 else 1
        assert P0*free==P
        for d,y,A,tau in product((5,16,19),(-3,-1,1,3),(-2,0,1),range(4)):
            if gcd(d,Q*P*y)>1:continue
            f=s//gcd(s,P)
            z=-f*y*(d*A+tau)
            assert all((z+f*y*(d*A+tau))%p==0 for p in pp if P0%p==0)
            ar+=1
sets=[(".29989",".300185"),(".28995",".29005"),(".5624",".5625"),
      (".2899",".2903"),("0",".0054"),("0",".00275"),("0",".023"),
      ("0",".055"),("0","1")]
out={};n=0
for S,N,q,B,b,g,h,lam,I in product(*(map(F,x) for x in sets)):
    n+=1
    K=(S/2,N+q+S-1)[int(I)]
    W=N-g; M=b+W+S-h-B; M3=M+S
    J=S-K-lam; Ell=3*S+b-B-h-J
    base=S-b-2*g-B+lam
    vals={"coherent regular":base+(W-M-Ell)/2,"coherent zero":base-M/2,
          "negative triple width ratio":W-M3}
    for k,v in vals.items():out[k]=max(out.get(k,-100),v)
assert out=={"coherent regular":F("-.1744175"),"coherent zero":F("-.0733325"),
            "negative triple width ratio":F("-.28648")}
print(ar,"literal role/carrier checks;",n,"exact corners:",out)
