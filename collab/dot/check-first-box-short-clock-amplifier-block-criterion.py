#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product

rows=0
for a,z,lo,hi in product((3,5,7,11),(-61,-47,53,67),(-80,-44,-12),(53,81,104)):
    G=(hi-lo)//a
    boxes={c:[v for v in range(lo,hi+1) if v%a==c] for c in range(a)}
    assert max(map(len,boxes.values()))<=G+1
    actual={(v,vp) for vs in boxes.values() for v in vs for vp in vs if v!=vp}
    rerun={(v,v+d) for v in range(lo,hi+1) for d in range(lo-v,hi-v+1) if d and d%a==0}
    assert actual==rerun
    for d in (-2*a,-a,a,2*a):
        left,right=max(lo,lo-d),min(hi,hi-d)
        if left>right:continue
        points={k0+z*v for v in range(left,right+1) for k0 in range(abs(z))}
        assert len(points)==(right-left+1)*abs(z)
        assert max(points)-min(points)+1==len(points)
        rows+=1
assert rows

corn=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y; B=p+e0-D; FF=N-B; H=2*D-(1-N-B); a=F('.018')
    base=2*H-B
    corn.append((a-FF,-2*D,base+3*D/4-B/2,base+3*D/4-B/2+F('.0315')*F(3,2),
                 base-F('.035')+F('.0315'),2*H-2*D,H-FF-B/2,H-D+D/2+B/4-N/2))
out=list(map(max,zip(*corn)))
assert out==list(map(F,('-.029215','-.399630','-.048295','-.001045','-.020620',
                        '-.054800','-.056220','-.041810'))),out
print(f"{rows} signed merged U intervals at exact amplifier-divisible shifts, {len(corn)} corners")
print("diagonal, same-prime, kappa-diagonal, larger small conductor, high-divisor, repeated q, shared same/opposite", [float(x) for x in out])
