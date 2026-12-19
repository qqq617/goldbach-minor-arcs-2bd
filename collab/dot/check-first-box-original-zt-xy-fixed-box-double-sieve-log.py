"""Finite checks of the arithmetic normalizations; not the analytic mean/sieve."""
from fractions import Fraction as F
from math import gcd
from itertools import product

first = second = total = 0
for A in range(6, 61, 2):
    rows = []
    for U,q,m in product(range(2,19),range(1,14),range(1,12)):
        if gcd(U,A)!=1 or gcd(q,A)!=1 or gcd(U,q)!=1:
            continue
        n=A-U*m
        if n<=0 or n%q:
            continue
        c=n//q
        h=gcd(m,c)
        assert A%h==0 and gcd(U,c)==1
        assert gcd(m//h,q)==1 and pow(m//h,-1,q)*(A//h)%q==U%q
        first+=1
        r=c//h
        assert gcd(m//h,r)==1 and pow(m//h,-1,r)*(A//h)%r==U%r
        second+=1
        rows.append((m,c,h))
    for m,c,h1 in rows:
        for mp,cp,h2 in rows:
            dr,ds=mp-m,cp-c
            if abs(dr)>4 or abs(ds)>5:
                continue
            assert dr%h2==(-m)%h2 and ds%h2==(-c)%h2
            assert (-dr)%h1==(-mp)%h1 and (-ds)%h1==(-cp)%h1
            total+=1

N,C,Q,M,p0=(F(".589900"),F(".562500"),F(".440220"),F(".409900"),
            F(".062500"))
assert N-C==F(".027400") and N-Q==F(".149680")
assert 6*F(".001000")<F(".027300")<N-C
assert F(".559780")-p0-2*F(".001000")>F(".495")
assert M-2*F(".001000")>F(".407")
assert F(".062450")-F(".002620")>F(".059800")
for lu,lm in ((0,0),(1,0),(0,1)):
    assert (2*lu+2*lm-4)/2<=-1
print(f"{first} first/second unit APs each; {total} reciprocal shift residues; exact frame")
