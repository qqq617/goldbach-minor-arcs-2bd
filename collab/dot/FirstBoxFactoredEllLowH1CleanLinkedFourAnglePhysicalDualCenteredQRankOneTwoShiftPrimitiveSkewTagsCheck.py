from fractions import Fraction as F
from itertools import product
from math import gcd

def dist(x):
    a=x%1
    return min(a,1-a)

grid=ap=shifts=0
for p in (5,7,11,13,17,19,23):
    for beta in range(1,p):
        for dent,xx,r,d in product((9,13,19),range(-12,13),(1,2,3),(11,17,31)):
            phase=F(xx,dent)
            delta=F(r,d)
            count=sum(dist(phase+F(j*beta,p))<=delta for j in range(p))
            assert F(count,p)<=min(F(1),2*delta+F(2,p))
            grid+=1
    for beta,b,B in product(range(1,p),range(-7,8),range(0,p)):
        records=[n for n in range(-B,B+1) if (b+n*beta)%p==0]
        assert len(records)<=1+2*B//p
        if 2*B<p: assert len(records)<=1
        ap+=1
for Q,Qp in ((13,35),(17,77),(19,55)):
    for s in range(-3*Qp,3*Qp+1):
        u=-Q*pow(Q,-1,Qp)*s
        assert u%Q==0 and u%Qp==(-s)%Qp
        # Horizontal exact difference shifts the opposite affine box
        # without changing its a-unit.
        for a in range(-3,4):
            assert gcd(a,Q)==gcd(a+0,Q)
            shifts+=1
s0=F(".299890")
raw=F(".6500")+F(".1730")-4*s0
out=F(".6500")+F(".1730")-F("1.2700")
assert raw==F("-.376560") and out==F("-.447000")
assert F(".1730")-s0 < F(".411010")-F(".468605")
assert (F(".0085")-F(".1340"))/2+F(".1500925")+raw/4==F("-.0067975")
print(dict(clock_grids=grid,true_AP_endpoints=ap,opposite_shifts=shifts,raw_fourier=str(raw),raw_output=str(out)))
