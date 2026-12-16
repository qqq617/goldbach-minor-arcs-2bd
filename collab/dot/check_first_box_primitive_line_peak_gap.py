from fractions import Fraction as F
from itertools import product
from math import gcd
count=0
for p in (11,13,17,19):
    X=4
    for d1,v0,v,n0,vp in product(range(1,p),range(-2,3),range(-2,3),range(-1,2),range(-2,3)):
        a1=v0*d1+p*n0;n1=a1-d1*v
        if not n1: continue
        if vp==v0: assert sum((n1+de)%p==0 for de in range(-X,X+1))<=1
        for d2,de in product(range(p),range(-X,X+1)):
            n2=n1+de;a2=n2+d2*vp
            if vp!=v0:
                target=-n2*pow((vp-v0)%p,-1,p)%p
                assert ((a2-v0*d2)%p==0)==(d2==target)
            else: assert ((a2-v0*d2)%p==0)==(n2%p==0)
            count+=1
assert count==2772000
for Q,QQ in ((5*7*11,13*17*19),(5*13*17,7*11*19)):
    assert gcd(Q,QQ)==1
    for d,dd in product(range(-40,41),repeat=2):
        if gcd(Q,d)==gcd(QQ,dd)==1: assert Q*dd!=QQ*d
mx=[-1,-1]
for z,s,q,g in product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625')),map(F,('.2895','.29010'))):
    p=q-s;h=z+s+q-1;v=s-h;d=h+2*s-g;U=d+3*s-g
    assert d>s>F('.27') and v+F('.0027')<s
    vals=[(p-z)/2+(U+d)/2+2*v-4*s+F('.27')/2,(p-z)/2+(U+d)/2+F('1.5')*v-F('3.5')*s]
    mx=[max(x,y) for x,y in zip(mx,vals)]
assert mx==[F('-.015375'),F('-.0741075')]
print(count,'modular cap checks; corners',*[float(x) for x in mx])
