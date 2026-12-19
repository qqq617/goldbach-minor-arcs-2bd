"""Mirror fixed-V' shift recovery and exact closed-frame powers."""
from fractions import Fraction as F
from itertools import product
from math import gcd

urows=0; combined=0
for u, pp, v in ((17,5,13),(19,7,23),(23,5,29)):
    for j in (-138,-19,-1,0,3,19,715):
        ux={}; bx={}
        for l,g in product(range(2,9), (-3,-2,-1,1,2,3)):
            d=u-l*g
            dj=d-j*g
            if not 0<d<2*u or gcd(g,u*pp*v)!=1:
                continue
            if gcd(dj,u)==1:
                x=g*pow(dj*pp*v,-1,u)%u
                assert x == -pow((l+j)*pp*v,-1,u)%u
                if x in ux:
                    assert ux[x]==l
                else:
                    ux[x]=l
                urows+=1
            if gcd(dj,u*pp)==1:
                x=g*pow(dj*v,-1,u*pp)%(u*pp)
                for G,D,Dj in bx.get(x,[]):
                    assert (g*D-G*d)==(g*Dj-G*dj)
                    assert (g*D-G*d)%(u*pp)==0
                bx.setdefault(x,[]).append((g,d,dj))
                combined+=1

co=((".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),(".062450",".062500"),
    (".062450",".062500"))
corners=tuple(product(*(tuple(map(F,p)) for p in co)))
rows=[]
for n,d,a,pi,po,ei,eo in corners:
    P=d+a; J=eo-a; R=po-d; I=ei-a+pi-d; S=J+R
    H=P+I+S+n-1; FF=n-P; K=H+I
    K0=F(".527"); delta=F(".500"); B=F(".150")
    E=H+delta-I; MJ=max(0,FF+n-J); bins=max(0,(I-B)/2)
    assert FF<J and H+I<n+R and H+B<I and delta>I+J
    rows.append((J+H-I+K0-delta,FF+H-I-J+bins,
                 H+J+MJ+max(0,H+I-S)-2*n-I+bins,
                 H+max(0,H+I-R)-I-n-J+bins,
                 H-R/2-J,H-R/2-n,H-R/2-n-J,
                 H+J+MJ-n-I+bins,max(0,H+B-n)+H-I-R/2,
                 J+E/2-I-S/2,(E+K)/2-n-S/2,
                 (FF+E)/2-I-S/2,(FF+E+K)/2-n-J-R/2))
want=tuple(map(F,("-.08795","-.0733725","-.0856875","-.1459225",
                 "-.0273575","-.2249075","-.2874075","-.0108725","-.2523575",
                 "-.318475","-.0061575","-.349670","-.00729")))
assert tuple(max(row[k] for row in rows) for k in range(len(want)))==want
print(urows,"actual u-shift rows,",combined,"combined shifted rows,",len(corners),"exact corners")
