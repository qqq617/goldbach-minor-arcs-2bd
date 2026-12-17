"""Check native reciprocal supports, composite disparities, exact rank sign."""
from fractions import Fraction as F
from itertools import product
from math import gcd

checks=0
for u,R,p,s in ((7,15,11,13),(11,49,17,19),(13,35,17,23)):
    c=u*R
    assert gcd(c,p*s)==1
    L=(u-1)//2
    ns=[n for n in range(-L,L+1) if n]
    psn={p*s*n%c for n in ns}
    assert len(psn)==len(ns)
    assert len({X%u for X in psn})==len(ns)
    assert len({X%R for X in psn})==len(ns)
    Ap=[F((n%5)-2) for n in ns]
    Bp=[F((n%7)-1) for n in ns]
    A=[[F(0) for y in range(R)] for x in range(u)]
    B=[[F(0) for y in range(R)] for x in range(u)]
    for n,a,b in zip(ns,Ap,Bp):
        X=p*s*n%c
        x,y=X*pow(R,-1,u)%u,X*pow(u,-1,R)%R
        A[x][y]=a
        B[x][y]=b
        for v,w in ((u,R),(R,u)):
            for gap in range(v):
                Xp=(X+w*gap)%c
                for t,h0 in ((p,s*n),(s,p*n)):
                    h=Xp*pow(t,-1,c)%c
                    if h>c//2: h-=c
                    assert (h-h0)%w==0
                    ell=(h-h0)//w
                    assert (t*ell-gap)%v==0
                    assert gcd(ell,v)==gcd(gap,v)
                    checks+=1
    for y,z in product(range(R),repeat=2):
        ab=sum(A[x][y]*B[x][z] for x in range(u))
        assert y==z or ab==0
        ay=sum(row[y] for row in A)
        bz=sum(row[z] for row in B)
        proj=sum((row[y]-ay/u)*(other[z]-bz/u) for row,other in zip(A,B))
        assert proj==ab-ay*bz/u
        checks+=1
    assert sum(sum(row[y] for row in A)**2 for y in range(R))==sum(sum(x*x for x in row) for row in A)

for z,s,q in product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))):
    h=z+s+q-1
    assert h-s+F(".0054")+max(0,s-2*h+F(".0054"))+(s-z)/2<0
    assert F(".0054")-z<0
print(checks,"native/composite/left-rank identities and exact endpoint signs pass")
