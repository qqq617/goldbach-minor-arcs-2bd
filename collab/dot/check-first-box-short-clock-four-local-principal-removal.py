#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

centers=H0=phase=0
for p,z,A,a,U,g,y,sg in product((5,7,11),(-9,13,16),(6,18),(1,2),
                                (1,5,7,12,17),(-3,-1,1,2,3),range(-17,18),(-1,1)):
    if gcd(p,z*A*a*g)>1 or gcd(U,z)>1 or abs(g)>=p or (U*y+sg*A)%z:
        continue
    Up=U+a*z*g
    A1=(U*y+sg*A)//z
    B1=A1+a*g*y
    assert z*B1==Up*y+sg*A
    for sign,anchor,input0,input1 in ((1,U,A1,B1),(-1,Up,B1,A1)):
        a0=tuple(int((input0+sign*a*t*y)%p==0) for t in range(1,p))
        assert sum(a0)==int(gcd(input0*y,p)==1)
        assert a0[g%p-1]==int(input1%p==0)
        centers+=1
        h0=tuple(int((anchor+sign*a*z*t)%p!=0) for t in range(1,p))
        assert F(h0[g%p-1])-F(sum(h0),p-1)==-int((anchor+sign*a*z*g)%p==0)+F(int(anchor%p!=0),p-1)
        H0+=1
    if Up and A%Up and gcd(Up,z*p)==1:
        L0=A*pow(U,-1,abs(z))%abs(z)
        assert L0==A*pow(Up,-1,abs(z))%abs(z)
        # Add a second distinct Fourier prime for the left-projector splice.
        r=19
        if gcd(z*A*Up,r)==1:
            for h in (1,2,3):
                x=F(-sg*A*h*pow(Up*p,-1,abs(z*r)),z*r)
                zpart=F(-sg*h*L0*pow(p*r,-1,abs(z)),z)
                rpart=F(-sg*A*h*pow(z*p*Up,-1,r),r)
                assert (x-zpart-rpart).denominator==1
                ppart=F(-sg*A*h*pow(z*r*Up,-1,p),p)
                exact=F(-sg*A*h*pow(Up,-1,abs(z*p*r)),z*p*r)
                assert (exact-zpart-rpart-ppart).denominator==1
                phase+=1
assert min(centers,H0,phase)>0
corn=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y; B=p+e0-D; H=2*D-(1-N-B); Z=F('.0315')
    corn.append((H-D,2*H-2*D,-2*D,-4*D,Z+H-B-2*D))
out=list(map(max,zip(*corn)))
assert out[:4]==list(map(F,('-.0274','-.0548','-.39963','-.79926')))
assert out[4]<0
print(f"{centers} exact two-anchor unit centers and {H0} zero tests; {phase} signed CRT principal splices")
print(f"{len(corn)} corners: {[float(x) for x in out]}")
