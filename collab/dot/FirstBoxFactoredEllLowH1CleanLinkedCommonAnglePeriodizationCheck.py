#!/usr/bin/env python3
"""Exact finite anchor reindex, fixed moment periodization, and true divisor averages."""
from fractions import Fraction as F
from itertools import product
from math import comb,factorial,gcd,prod

def conv_box(r,x):
    if abs(x)>=F(r,2):return F(0)
    return sum(F((-1)**k*comb(r,k),factorial(r-1))*max(0,x+F(r,2)-k)**(r-1)
               for k in range(r+1))
def moments(r,s,powers,bump=((F(0),F(1)),)):
    # Point smoothing is only a finite test. Convolution by any C∞_c test preserves
    # the same vanished Fourier jets by multiplication, as proved in the note.
    out=[F(0)]*powers
    for j in range(-r-6,r+7):
        x=s+j
        w=sum(b*conv_box(r,x-a) for a,b in bump)
        for k in range(powers):out[k]+=w*x**k
    return out

mtests=anchor=weights=mucheck=0
for r in (2,3,4,5,7,10):
    for bump in (((F(0),F(1)),),((F(-1,7),F(1,4)),(F(0),F(1,2)),(F(1,7),F(1,4)))):
        a=moments(r,F(0),r,bump)
        assert a[0]==1 and a[1]==0
        for den in (2,3,7,11):
            for num in range(-2*den,3*den+1):
                assert moments(r,F(num,den),r,bump)==a
                mtests+=r

for zero in ((),(3,),(2,3)):
    pp=(7,11,13,17)
    m=prod(pp)
    act=tuple(i for i in range(4) if i not in zero)
    PA=prod(pp[i] for i in act)
    for angles0 in product((-1,0,2),repeat=len(act)):
        angles=dict(zip(act,angles0))
        A=sum(a*(PA//pp[i])*pow(PA//pp[i],-1,pp[i]) for i,a in angles.items())%PA
        anchors=[(act[0],),tuple(i for i in act if angles[i]==angles[act[0]])]
        for which,d,ell,tau,k,b in product(anchors,(5,8,9),(-4,-2,1,3),(0,1),(-1,1),(-3,-1,0,2,4)):
            if gcd(d,m)>1 or gcd(ell,m)>1:continue
            if tau>=d:continue
            pstar=prod(pp[i] for i in which);astar=angles[act[0]]
            u=next(u for u in range(2,d) if gcd(u,d)==1)
            xi0=3
            T0=(xi0*pow(u,-1,d))%d
            T=T0+tau
            n=ell*(T+d*A)-PA*k
            z,rem=divmod(ell*(T+d*astar)-n,pstar)
            assert rem==0
            for i in act:
                p=pp[i]
                gam=n*pow(d*ell,-1,p)%p
                yi,r=divmod(T+d*angles[i]-d*gam,p)
                assert r==0 and (yi-T*pow(p,-1,d))%d==0
                Tup=T+d*b;ap=angles[i]-b
                yp,rp=divmod(Tup+d*ap-d*(gam+3*p),p)
                assert rp==0 and yp==yi-3*d
                assert (pstar*z+d*ell*(ap-(astar-b)))%p==0
                assert F(angles[i])+F(T,d)==F(ap)+F(Tup,d)
            assert n==ell*(T+d*b+d*(astar-b))-pstar*z
            assert (-n*pow(m,-1,d)*u + ell*xi0*pow(m,-1,d)
                    -(pstar*z-ell*tau)*pow(m,-1,d)*u)%d==0
            anchor+=1
for ss in (F(0),F(1,3),F(7,11),F(9,7)):
    r=5
    def W(a,s):
        x,y=(a[0]+s,a[1]+s)
        if abs(x)>2 or abs(y)>2:return 0
        # Arbitrary fixed, unequal role weights; arbitrary true difference weight.
        return (3+x)*(5-y*y)*(1+abs(a[0]-a[1]))
    for eq in (False,True):
        raw=sum(W(a,ss) for a in product(range(-6,7),repeat=2) if (a[0]==a[1])==eq)
        per=sum(conv_box(r,ss+b)*W(a,ss+b)
                for a in product(range(-6,7),repeat=2) if (a[0]==a[1])==eq
                for b in range(-7,8))
        assert raw==per
        weights+=1
def mu(n):
    s=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p;s=-s
            if n%p==0:return 0
        p+=1
    return -s if n>1 else s
for d in (4,8,9,15,16,21,25,36):
 for ell in range(-40,41):
    assert sum(mu(a) for a in range(1,d+1) if d%a==ell%a==0)==(gcd(ell,d)==1)
    mucheck+=1
print("exact moments, signed anchor shifts, whole topology sums, composite means:",
      mtests,anchor,weights,mucheck)
