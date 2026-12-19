"""Exact closed-frame audit for the small unit-a band."""
from fractions import Fraction as F
from itertools import product

pairs=((".259950",".260050"),(".199815",".200060"),("0",".002620"),
       (".499950",".500000"),(".499950",".500000"),
       (".062450",".062500"),(".062450",".062500"))
corners=tuple(product(*(tuple(map(F,p)) for p in pairs)))
eligible=[(v,lam) for v in range(8) for lam in range(8) if not(v&lam) and lam&5!=5]
D=F(".380000")
bounds={}
for v,lam in eligible:
    diag=[]; vol=[]
    for n,d,j,pi,po,ei,eo in corners:
        P=d+j; J=eo-j; R=po-d; S=J+R; I=ei-j+pi-d
        H=P+I+S+n-1; K=H+I; f=n-P; C=n+S; target=2*n+2*I+S
        primes=(n,J,R)
        e=lambda mask: sum(x for i,x in enumerate(primes) if mask>>i&1)
        L=e(lam); C0=C-e(v|lam)
        E=2*H if lam==0 else 2*H-J if lam==2 else H
        assert R+J<D<C-P and K<n+R and H>J and H<min(n,R)
        common=P+L-C-target+(C0+max(C0,D)+D+f+E)/2+I
        diag.append(common+C0)
        vol.append(common+I+(K-L)/2)
    bounds[v,lam]=(max(diag),max(vol))
wants=(F("-.0161350"),F("-.0036575"))
assert len(corners)==128 and len(eligible)==24
assert bounds[0,0]==wants
assert tuple(max(row[k] for row in bounds.values()) for k in [0,1])==wants
print(len(corners), "corners across",len(eligible), "masks;",*map(float,wants))
