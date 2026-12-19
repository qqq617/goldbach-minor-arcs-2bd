"""Phase-ratio checks and exact unrestricted-projector exponent ledger."""
from fractions import Fraction as F
from itertools import product
from math import gcd

phase=0; nonunit_reference=0
for u,p,R,ell,g,j,q,k,A in product(
    (17,19),(5,7),(29,31),(2,3,4),(-3,-2,-1,1,2,3),(-194,-3,0,1,141),
    (11,13),(-4,1,3),(37,41)):
    c=u*p*R; d0=u-ell*g; dj=d0-j*g
    if gcd(q*g,c)!=1 or gcd(dj,c)!=1:
        continue
    if gcd(d0,c)!=1:
        nonunit_reference+=1
        continue
    diff=A*k*g*(pow(q*dj,-1,c)-pow(q*d0,-1,c))
    chis=A*k*j*g*g*pow(q*dj*d0,-1,c)
    assert (diff-chis)%c==0
    phase+=1
assert phase and nonunit_reference

co=((".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),(".062450",".062500"),
    (".062450",".062500"))
allrows=tuple(product(*(tuple(map(F,p)) for p in co)))
maxima={}; companion=[]
for n,d,a,pi,po,ei,eo in allrows:
    P=d+a; J=eo-a; R=po-d; I=ei-a+pi-d; S=J+R
    H=P+I+S+n-1; FF=n-P; K=H+I; T=2*n+2*I+S
    val=lambda m:(J if m&1 else 0)+(R if m&2 else 0)
    for v,lam in product(range(4),repeat=2):
        if v&lam:
            continue
        b=S-val(v|lam); L=val(lam); C=n+b
        M=0 if b==S else n if b==0 else max(0,FF+n-b)
        E=2*H if lam==0 else 2*H-J if lam==1 else H
        W=L
        if lam&2:
            W-=R
            E+=R+max(0,H+R-I)
        base=W+(2*n+b+M+E)/2+I-T
        for k,z in enumerate((base+C,base+I+(K-L)/2)):
            idx=(v,lam,k)
            maxima[idx]=max(maxima.get(idx,-100),z)
    companion.append((S/2+H-3*n/2-I,H+K/2-3*n/2-S/2,
                      H/2+S-I-(n+R)/2,(H+K-n)/2-(n+R)/2))
assert max(z for (v,l,k),z in maxima.items() if v or l)==F("-.0033975")
assert (maxima[0,0,0],maxima[0,0,1])==(F(".0038925"),F(".0178025"))
assert tuple(max(z[k] for z in companion) for k in range(4))==tuple(map(F,(
    "-.3861325","-.1122225","-.18745","-.043565")))
print(len(allrows),"exact corner rows;",phase,"unit phases and",nonunit_reference,"nonunit references")
