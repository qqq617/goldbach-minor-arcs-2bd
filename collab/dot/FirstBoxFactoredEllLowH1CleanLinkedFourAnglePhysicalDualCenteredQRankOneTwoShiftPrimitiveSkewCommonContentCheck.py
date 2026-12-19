from itertools import product
from math import gcd,lcm
from fractions import Fraction as F

def divs(x): return [d for d in range(1,x+1) if x%d==0]
scalar=pair=nonunit=0
for f in (6,10,15,21,30,42,66):
    for ar in divs(f):
        c=f//ar
        rays=[]
        for bh,ba in product(range(-8,9),range(1,13)):
            if gcd(bh,ba)!=1: continue
            k=gcd(ar,ba)
            r=-ar*bh//k
            assert gcd(r,ba//k)==1
            eta=gcd(ar,r)
            assert eta==ar//k
            m=gcd(bh,c*ba)
            assert c%m==0
            U=c*ba//m
            assert U!=0 and U%k==0
            rays.append((eta,k,U))
            scalar+=1
        for i in range(0,len(rays),4):
            e1,k1,U1=rays[i]
            for e2,k2,U2 in rays[::5]:
                eta=gcd(e1,e2)
                assert lcm(k1,k2)==ar//eta
                assert (U1*U2)%(ar//eta)==0
                physical_X=c*(1+i)
                assert physical_X%c==0
                assert f==c*eta*(ar//eta)
                assert all(v!=0 for v in (U1,U2,physical_X))
                pair+=1
                nonunit+=e1>1 and e2>1
raw=F(".0500")+F(".6600")-F(".1340")+F(".3460")-F("1.3000")+F(".0040")
base=(F(".0085")-F(".1340"))/2+F(".1500925")
assert raw==F("-.374000") and base+raw/4==F("-.0061575")
assert base+F("-.373000")/4==F("-.0059075")
print(dict(scalar=scalar,common_pair=pair,both_nonunit=nonunit,raw=str(raw)))
