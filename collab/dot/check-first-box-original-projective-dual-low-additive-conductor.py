"""Exact additive-conductor identities and closed-corner arithmetic."""
from fractions import Fraction as F
from itertools import product

def mu(n):
    s=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            s=-s
            if n%p==0:
                return 0
        p+=1
    return -s if n>1 else s

def c(l,z):
    return sum(d*mu(l//d) for d in range(1,l+1) if l%d==z%d==0)

def f(x):
    return x*x*(3-x)**2 if F(1,4)<=x<=3 else F(0)

def g(x):
    return (9-x*x)**2 if abs(x)<3 else F(0)

checks=classes=0
for X,Y,delta in product((2,4,7,13),(2,3,6),(-80,-17,-6,1,4,9,15,18,25,60)):
    z=F(delta,X*Y)
    maxm=3*max(X,Y)
    def D(m):
        return f(F(m,X))*g(F(delta,m*Y))-f(F(m,Y))*g(F(delta,m*X))
    def Phi(t):
        return f(t)*g(z/t)/t
    original=sum(f(F(m,X))*g(F(delta//m,Y))-g(F(m,X))*f(F(abs(delta)//m,Y))
                 for m in range(1,abs(delta)+1) if delta%m==0)
    assert original==sum(D(m) for m in range(1,maxm+1) if delta%m==0)
    K={}
    for l in range(1,maxm+1):
        K[l]=sum(D(m)/m for m in range(l,maxm+1,l))
        normalized=F(1,X)*sum(Phi(F(m,X)) for m in range(l,maxm+1,l))
        normalized-=F(1,Y)*sum(Phi(F(m,Y)) for m in range(l,maxm+1,l))
        assert K[l]==normalized
        classes+=1
    assert original==sum(K[l]*c(l,delta) for l in K)
    checks+=1
assert checks==120 and classes==2550

ram=0
for z,L0 in product(range(1,81),range(1,41)):
    lhs=sum(F(abs(c(l,z)),l) for l in range(1,L0+1))
    rhs=sum(F(1,k) for e in range(1,z+1) if z%e==0 for k in range(1,L0//e+1))
    assert lhs<=rhs
    ram+=1
assert ram==3200

C=tuple(product(*(tuple(map(F,p)) for p in (
    (".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),
    (".062450",".062500"),(".062450",".062500")
))))
lam=F(".563000")
zeta=F(".012000")
best=-1
minX=minY=min_gap=1
for n,d,j,pi,po,ei,eo in C:
    P=d+j; J=eo-j; R=po-d; I=ei-j+pi-d; S0=J+R
    H=P+I+S0+n-1; K=H+I; C0=n+S0
    X=2*I+K-C0; Y=C0
    target=2*n+2*I+S0
    E=2*I+2*H
    minX=min(minX,X)
    minY=min(minY,Y)
    min_gap=min(min_gap,X-Y)
    A=11*(lam+zeta-min(X,Y))
    best=max(best,C0+n/2+E-target+A/2)
assert len(C)==128
assert minX==F(".641560") and minY==F(".619670")
assert min_gap>F(".02") and best==F("-.011320")
print(checks,classes,ram,len(C),minX,minY,best)
