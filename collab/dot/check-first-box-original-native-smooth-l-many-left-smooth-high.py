"""Exact high shift and adjoining whole low-band margins."""
from fractions import Fraction as F
from itertools import product

ranges=((".259950",".260050"),(".199815",".200060"),("0",".002620"),
        (".499950",".500000"),(".499950",".500000"),
        (".062450",".062500"),(".062450",".062500"))
corners=tuple(product(*(tuple(map(F,p)) for p in ranges)))
D=F(".385"); eps=F(".001")
shift=[]; low={}
for n,d,a,pi,po,ei,eo in corners:
    P=d+a; J=eo-a; R=po-d; S=J+R
    I=ei-a+pi-d; H=P+I+S+n-1; K=H+I; FF=n-P; C=n+S
    target=2*n+2*I+S
    shift.append((FF+C-D-R,n-R,FF+C-D-R+eps))
    assert S<D<C-P
    val=lambda mask: sum(x for i,x in enumerate((n,J,R)) if mask>>i&1)
    for v,lam in product(range(8),repeat=2):
        if v&lam or lam&5==5:
            continue
        l=val(lam); C0=C-val(v|lam)
        E=2*H if lam==0 else 2*H-J if lam==2 else H
        base=P+l-C-target+(C0+max(C0,D)+D+FF+E)/2+I
        for k,z in enumerate((base+C0,base+I+(K-l)/2)):
            low[v,lam,k]=max(low.get((v,lam,k),-100),z)
want_shift=tuple(map(F,("-.002215","-.039840","-.001215")))
assert tuple(max(row[k] for row in shift) for k in (0,1,2))==want_shift
want_low=tuple(map(F,("-.013635","-.0011575")))
assert tuple(max(z for ix,z in low.items() if ix[2]==k) for k in (0,1))==want_low
assert tuple(low[0,0,k] for k in (0,1))==want_low
print(len(corners),"closed-frame corners; shifted exterior and whole adjoining low band audited")
