"""Check shifted determinants (including old nonunit rows), Schur degrees, and scales."""
from fractions import Fraction as F
from itertools import product
from math import gcd

shift_rows=0; old_nonunit=0
for u,r in ((17, 7*23), (19, 7*23), (17, 5*7), (19, 5*7)):
    raw=[]
    for l,g in product(range(2,9), (-3,-2,-1,1,2,3)):
        d=u-l*g
        if 0<d<2*u and gcd(g,r)==1:
            assert gcd(g,d)==1
            raw.append((l,g,d))
    for j in (-175,-17,-1,0,1,7,93):
        image={}
        for l,g,d in raw:
            dj=d-j*g
            if gcd(dj,r)!=1:
                continue
            x=(g*pow(dj,-1,r))%r
            old_nonunit+=gcd(d,r)!=1
            for _l,G,D,Dj in image.get(x,[]):
                assert g*Dj-G*dj==g*D-G*d
                assert (g*D-G*d)%r==0
                if g*D==G*d:
                    assert (g,d)==(G,D)
                else:
                    assert abs(F(g,d)-F(G,D))>=F(r,4*u*u)
            image.setdefault(x,[]).append((l,g,d,dj))
            shift_rows+=1
assert old_nonunit>0

# A narrow discrepancy in either sign ray, with a genuine V residue equality.
slots=[(s,h) for s in (13,17,19,23,29,31,37,41) for h in range(-6,7) if gcd(h,s)==1]
r=11
pairs=0
for s,h in slots:
    for S,H in slots:
        k=h*S-H*s
        for anchor in (-89,89):
            if k%r==0 and abs(k-anchor)<=18:
                assert (pow(h,-1,s)*r*(k//r)-S)%s==0
                assert (-pow(H,-1,S)*r*(k//r)-s)%S==0
                pairs+=1
assert pairs>0

co=((".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),(".062450",".062500"),
    (".062450",".062500"))
corners=tuple(product(*(tuple(map(F,p)) for p in co)))
rows=[]
for n,d,a,pi,po,ei,eo in corners:
    P=d+a; J=eo-a; R=po-d; Ri=pi-d; I=ei-a+Ri; S=J+R
    H=P+I+S+n-1; FF=n-P; K=H+I
    delta=F(".500000"); K0=F(".527000"); B=F(".150000")
    E=H+delta-I; MR=max(0,FF+n-R); MJ=max(0,FF+n-J); bins=max(0,(I-B)/2)
    assert H+B<I and H+I<n+R and delta>I+J
    rows.append((S+H-n-I+K0-delta,
                 H+R+MR-n-I-J+bins,
                 H+J+MJ+max(0,H+I-n-J)-n-I-R+bins,
                 H+max(0,H+I-n)-I-S+bins,
                 H-n/2-J,H-n/2-R,H-n/2-S,
                 H+J+MJ-n-I+bins,
                 max(0,H+B-R)+H-I-n/2,
                 (E+S)/2-n-I, (E+K)/2-n-S/2,
                 J+(R+MR+E-J)/2+R-n-I-S,
                 J+(R+MR+E-J+K-J)/2-n-S))
want=tuple(map(F,("-.047815","-.0733725","-.0856875","-.1459225",
                 "-.00729","-.244975","-.307475","-.0108725","-.272425",
                 "-.278535","-.0061575","-.329725","-.0273575")))
assert tuple(max(row[k] for row in rows) for k in range(len(want)))==want
print(shift_rows,"actual shifted rows,",old_nonunit,"old nonunit rows,",
      pairs,"finite degree records and",len(corners),"exact corners")
