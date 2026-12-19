"""Exact cosets, AP Euler envelope, content-prime sign and corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

coset=ap=sign=0
for N, e, c, Z, X in product((15,35,105),(1,2,3,5,7,11,15),(1,2,3),(-5,-1,0,3,7),(-9,-2,0,1,8)):
    for R0 in (-2,-1,0,1,2):
        for v in range(e):
            Rprim=F(N*v,e)+N*R0-c*Z*X
            assert (e*Rprim+e*c*Z*X)%N==0
            assert Rprim-F(N*v,e)+c*Z*X==N*R0
            coset+=1
        R=-e*c*Z*X+N*R0
        v=R0%e
        assert (F(R,e)-F(N*v,e)+c*Z*X)%N==0
        coset+=1

for L,g,c0 in product((F(3,2),F(2),F(5,2),F(8),F(9,2)),range(1,25),(F(-7,3),F(0),F(4,7),F(3))):
    for r in range(g):
        # Tent function of total variation 2, integral L.
        F0=lambda n:max(F(0),1-abs(F(n)-c0)/L)
        subtotal=sum(F0(t) for t in range(-25,26) if (t-r)%g==0)
        whole=sum(F0(t) for t in range(-25,26))
        assert abs(subtotal-L/g)<=2
        assert abs(subtotal-whole/g)<=4
        ap+=1

N=5*7*11
for p,d,c,Z,x0,k,j in product((5,7,11),(2,3,4,6),(1,2),(-6,-1,0,3,7),(-4,-1,1,2,4),
                                (-3,-1,1,3),(-7,-2,-1,1,2,7)):
    R0=(N//p)*k-c*Z*d*x0
    if gcd(R0,d*x0)!=1 or (R0+c*Z*d*x0)%p==0 or gcd(j*x0,N)>1:
        continue
    Xb=p*d*x0
    Rb=p*R0
    assert (Rb+c*Z*Xb)%N==0 and gcd(Rb,Xb)==p
    A0=(j*R0)%d
    h=(A0-j*R0)//d
    a=j*x0
    assert d*h-A0==-j*R0
    C=d*h-A0-d*a*c*Z
    assert C%(N//p)==0 and C%p!=0
    assert F(int(C%p==0))-F(1,p)==-F(1,p)
    sign+=1

Emax=2*F('.0085')+2*F('.2903')+F(5,2)*F('.300185')
assert Emax==F('1.3480625')<F('1.350')
loss=2*F('.29005')+F('1.350')-6*F('.299890')
assert loss==F('.13076')
assert F('.0873425')-(2*F('.299890')-loss)/4==F('-.0299125')
print('coset, quadrature, content prime sign cases:',coset,ap,sign)
