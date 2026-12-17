"""Exact shared and independent shifts in the mixed odd (V∩Z,Z) Gram."""
from fractions import Fraction as F
from itertools import product

u,R,pe,qe=5,19,17,23
c=u*R
lifts=diag=origin=0
for free,shared in ((11,13),(13,11)):
    for killed_even in (1,qe):
        Pe=pe*qe//killed_even
        for a,ga,eta,b in product(range(-6,7),range(-4,5),
                                   range(-(free//2),free//2+1),(-Pe,-1,0,1,Pe)):
            A=Pe*(a-eta)-free*b
            if A%R:
                continue
            t=A//R
            V=t*shared*killed_even
            n1=shared*a+free*ga
            ne=killed_even*(b+Pe*(F(ga,shared)+F(eta,free)))
            lam1=F(ga,shared)+F(a,free)
            lam2=F(ga,shared)+F(eta,free)+F(b,Pe)
            assert lam1==F(n1,free*shared) and lam2==ne/(pe*qe)
            assert lam1-lam2==F(R*V,free*shared*pe*qe)
            if killed_even==1:
                assert (R*t*pow(free*pe,-1,qe)+b*pow(pe,-1,qe))%qe==0
            if V==0:
                assert b%Pe==0 and (a-eta)%free==0
                assert lam1==lam2
                diag+=1
            # Unique gamma (signed rep) may equally be counted by n1.
            gmod=n1*pow(free,-1,shared)%shared
            gs=gmod-shared if gmod>shared//2 else gmod
            assert gs==ga and (n1-free*gs)//shared==a
            lifts+=1
    for h in range(-50,51):
        X=pe*h%c
        k=(pe*h-X)//c
        for eta in range(free):
            a=F(X*eta*pow(free,-1,c),c)-F(eta*pe*h,c*free)
            b=-F(eta*(X*pow(c,-1,free)+k),free)
            assert (a-b).denominator==1
            origin+=1
        assert ((X*pow(c,-1,free)+k)%free==0)==(h%free==0)

for z,s,Q in product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))):
    h=z+s+Q-1
    assert h-s<0 and z-2*s+F(".0081")<0 and h-3*s<0
assert diag
print(lifts,"native mixed returns;",diag,"retained rational diagonals;",origin,
      "physical selector phases and exact signed cutoff costs")
