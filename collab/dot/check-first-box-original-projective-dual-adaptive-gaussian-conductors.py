"""Exact scales for the adaptive Gaussian additive-conductor comparison."""
from fractions import Fraction as F
from itertools import product

# Check that the true scale-pair's two normalized steps are both inside
# the claimed real Poisson aperture, with no inversion of a in the cap.
steps=0
for X,Y,a,z in product((100,200,500),(80,160,400),(1,2,4,8),(F(1,10),F(1),F(2))):
    zstar=min(1,abs(z))
    testing=F(9,10)
    cap=min(X,Y)*zstar*testing/a
    for l in range(1,int(cap)+1):
        for b in (F(a),F(1,a)):
            assert max(F(l,X)/b,F(l,Y)/b)<=testing*zstar
            steps+=1
assert steps>0

C=tuple(product(*(tuple(map(F,p)) for p in (
    (".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),
    (".062450",".062500"),(".062450",".062500")
))))
base=-1
minB=1
for n,d,j,pi,po,ei,eo in C:
    P=d+j; J=eo-j; R=po-d; I=ei-j+pi-d; S0=J+R
    H=P+I+S0+n-1; K=H+I; C0=n+S0
    X=2*I+K-C0; Y=C0
    target=2*n+2*I+S0
    E=2*I+2*H
    minB=min(minB,X,Y)
    base=max(base,C0+n/2+E-target)
assert len(C)==128 and base==F(".240445")
assert base-11*F(".046000")/2==F("-.012555")
assert base-200*F(".003000")/2==F("-.059555")
assert minB-F(".012000")-F(".003000")==F(".604670")
print(steps,len(C),base,minB,base-11*F(".046000")/2,base-200*F(".003000")/2)
