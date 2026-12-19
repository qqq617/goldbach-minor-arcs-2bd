"""Exact toy arithmetic for Fourier major arcs and all 128 closed corners."""
from collections import defaultdict
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import gcd, pi

def w(m,n):
    return F(m*m-n*n,1+m*m+n*n) if abs(m)<=3 and abs(n)<=4 else F(0)

# The finite generating coefficients preserve the literal axes and factor 1/2.
planes=0
for X,Y in product((1,2,4),(1,3,5)):
    c1=defaultdict(F)
    c2=defaultdict(F)
    for m,n in product(range(-3*X,3*X+1),range(-4*Y,4*Y+1)):
        c2[m*n]+=F(1,2)*w(F(m,X),F(n,Y))
        if m>0 and n:
            c1[m*n]+=w(F(m,X),F(n,Y))
    c2[0]-=F(1,2)*sum(w(F(m,X),0) for m in range(-3*X,3*X+1))
    c2[0]-=F(1,2)*sum(w(0,F(n,Y)) for n in range(-4*Y,4*Y+1))
    assert all(c1[k]==c2[k] for k in set(c1)|set(c2))
    planes+=1
assert planes==9

complete=0
for b in range(1,41):
    roots=[exp(2j*pi*y/b) for y in range(b)]
    for a in range(b):
        if gcd(a,b)!=1:
            continue
        assert abs(sum(roots[(a*m*n)%b] for m,n in product(range(b),repeat=2))-b)<1e-8
        complete+=1
assert complete==490

locks=tests=0
for ss,pp in (((22,39,85,133),(2,3,5,7)),((38,69,145,217),(2,3,5,7))):
    M=ss[0]*ss[1]*ss[2]*ss[3]
    assert all(gcd(ss[i],ss[j])==1 for i in range(4) for j in range(i))
    pstar=37
    for s,p in zip(ss,pp):
        for d,b,r,k in product((1,p,pstar,p*pstar),range(1,20),(1,2,7),(-9,-2,0,2,9)):
            if gcd(r,b)>1:
                continue
            a=F(r,b)+F(k,13*b*M)
            y=a*d*M/s
            n=int(y+F(1,2))
            B=r*d*M-b*n*s
            assert B%s==0
            if abs(B)<s:
                assert B==0 and d*(M//s)%b==0 and (pstar*M)%b==0
                locks+=1
            tests+=1
assert (tests,locks)==(7360,3626)

C=tuple(product(*(tuple(map(F,p)) for p in (
    (".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),
    (".062450",".062500"),(".062450",".062500")
))))
best=-1
minGate=minPrime=1
for n,d,j,pi,po,ei,eo in C:
    P=d+j; J=eo-j; Ji=ei-j; I=Ji+pi-d; S0=J+po-d
    H=P+I+S0+n-1; C0=n+S0; B=2*n+2*I+S0
    best=max(best,(C0+n)/2+2*I+2*H+F(".031250")-B)
    minGate=min(minGate,H-max(J,Ji))
    minPrime=min(minPrime,J,Ji)
assert len(C)==128
assert (best,minGate,minPrime)==tuple(map(F,("-.0396725",".122240",".059830")))
assert 2*minPrime>F(".119000")
assert 2*F(".119000")+F(".062500")-8*minPrime<0
print(planes,complete,tests,locks,len(C),best)
