from fractions import Fraction as F
from itertools import product
from math import factorial

cent=(146161,147033,147325,499179,60769,147650)
mn=10**12; mx={}
for w in product((-5,5),repeat=6):
    a,b,c,p,e,s=[x+y for x,y in zip(cent,w)]
    nu=a+b+c; q=p+e; f=nu-q+s; h=nu+q+s-10**6
    L0=f+60000
    Dreg=120000+2*f-2*s
    vals={
       "raw_32x":32*L0-25*120000,
       "switch_L0_32x":32*(L0-2*s)+7*120000,
       "switch_reg_32x":32*Dreg+7*120000,
       "result_64x":64*(h+2*s-nu+f)+25*(60000-2*s+h)}
    for z,E in vals.items():
        mx[z]=max(mx.get(z,-10**12),E)
    mn=min(mn,43000-f)
assert mx=={"raw_32x":-175968,"switch_L0_32x":-5785568,
            "switch_reg_32x":-2961856,"result_64x":-185219}
assert mn==14749
count=0
for j in range(1,60,2):
    Bessel={2*v+j:F(2*j*(-1)**v,2**(2*v+j)*factorial(v)*factorial(v+j))
            for v in range(8)}
    assert min(Bessel)==j and all(Bessel[k]!=0 for k in Bessel)
    assert Bessel[j]==F(2*j,2**j*factorial(j))
    for power in range(0,15):
        Der={k:(k**power)*v for k,v in Bessel.items()}
        assert min(Der)==j and Der[j]!=0
        count+=1
assert F(1)-F(7,32)==F(25,32)
print(mx,mn,count)
