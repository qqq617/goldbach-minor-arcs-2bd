from itertools import product
from fractions import Fraction as F
from math import gcd

cent=(146161,147033,147325,499179,60769,147650)
W0=W1=-10**10; margin=10**10
for signs in product((-5,5),repeat=6):
    a,b,c,p,e,s=[x+y for x,y in zip(cent,signs)]
    n=a+b+c; q=p+e; f=n-q+s; h=n+q+s-10**6; R=2*s-h
    B=64*(h+s+f-n)
    W0=max(W0,B); W1=max(W1,B+32*(f+R)+7*110000)
    margin=min(margin,43000-f)
assert (W0,W1,margin)==(-7456064,-1072176,14749)

def U(q): return [u for u in range(q) if gcd(u,q)==1]
cnt=[0,0,0]
for r,s,a in product((11,13,17,19),(11,13,17,19),(2,3,5,7)):
    if r==s: continue
    p=r*s; hs=[x for x in range(-min(r,s)//4,min(r,s)//4) if x]
    values=[(-1)**j*(j%4-2) for j in range(len(hs))]
    for c,v in ((r,s),(s,r)):
        X=[pow(a*v*h,-1,c) for h in hs]
        assert len(set(X))==len(X)
        for x in X:
            # Unit exponents are all nonzero, so their exact cyclotomic sum is -1.
            assert sorted(x*m%c for m in U(c))==list(range(1,c))
            cnt[0]+=1
        pairs=sum(vals*vls*((c-1) if i==j else -1)
                  for i,vals in enumerate(values) for j,vls in enumerate(values))
        unit_mean=F(-sum(values),c-1)
        norm=pairs-(c-1)*unit_mean*unit_mean
        assert 0<=norm==c*sum(z*z for z in values)-F(c,c-1)*sum(values)**2
        cnt[1]+=1
    for d in range(1,20):
        if gcd(d,p)>1: continue
        assert sorted((d*m)%p for m in U(p))==U(p)
        cnt[2]+=1
print((W0,W1,margin),cnt)
