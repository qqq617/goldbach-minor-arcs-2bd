#!/usr/bin/env python3
"""Exact CRT Gauss, primitive pedestal, reciprocity, and carrier checks."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd

def divs(n): return [d for d in range(1,n+1) if n%d==0]
def phi(n): return sum(gcd(a,n)==1 for a in range(n))
def mu(n):
    v=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            v=-v
        p+=1
    return -v if n>1 else v

def divide(coef,p):
    a=coef[:]
    q=[0]*max(0,len(a)-len(p)+1)
    for i in range(len(q)-1,-1,-1):
        q[i]=a[i+len(p)-1]
        for j,x in enumerate(p): a[i+j]-=q[i]*x
    return q,a[:len(p)-1]
@lru_cache(None)
def cyclo(n):
    a=[-1]+[0]*(n-1)+[1]
    for d in divs(n)[:-1]:
        a,r=divide(a,cyclo(d))
        assert not any(r)
    return a
def rootzero(a,n): return not any(divide(a,cyclo(n))[1])

def leg(x,p):
    x%=p
    return (1 if pow(x,(p-1)//2,p)==1 else -1) if x else 0
def c4(x): return 0 if x%2==0 else (1 if x%4==1 else -1)
def c8(x): return 0 if x%2==0 else (1 if x%8 in (1,7) else -1)

cts=[0]*9
for q,chi in ((3,lambda x:leg(x,3)),(5,lambda x:leg(x,5)),
               (4,c4),(8,c8),(12,lambda x:c4(x)*leg(x,3))):
    base=[0]*q
    for x,y in product(range(q),repeat=2): base[(x+y)%q]+=chi(x)*chi(y)
    base[0]-=chi(-1)*q
    assert rootzero(base,q)
    cts[0]+=1
    for m in (1,2,3,5,6,7,10,14,15):
        if gcd(q,m)>1: continue
        n=q*m
        for z in range(-6,7):
            a=[0]*n
            for i in range(n):
                if gcd(i,n)==1: a[(i*z)%n]+=chi(i)
            ram=sum(d*mu(m//d) for d in divs(gcd(m,z)))
            for i in range(q):
                a[(i*m)%n]-=chi(m)*chi(z)*ram*chi(i)
            assert rootzero(a,n),(q,m,z)
            cts[1]+=1

for w in range(2,73):
    for q in divs(w)[1:]:
        s=F(0)
        for d in divs(q):
            p=F(phi(d),d)*sum(F(mu(a),a) for a in divs(w) if gcd(a,d)==1)
            assert p==F(phi(w),w)
            assert all((w//d)%a==0 for a in divs(w) if gcd(a,d)==1)
            s+=mu(q//d)*p
            cts[2]+=1
        assert s==0
        cts[3]+=1

for d0,d1,g,n0,n1,A in product(range(3,13),range(3,13),range(1,10),
                               (-5,-3,-1,1,2,4),(-4,-2,-1,1,2,5),(19,33)):
    b=gcd(g,d0)
    if gcd(g,d1)!=b or gcd(A,d0*d1)>1: continue
    f=F(A*g*(n0*d1-n1*d0),d0*d1)
    r=F(n0,d0//b)-F(n1,d1//b)
    assert (f.denominator==1)==(r.denominator==1)
    if f.denominator==1:
        assert A*g*(n0*d1-n1*d0)-int(f)*d0*d1==0
        cts[4]+=1
        if r!=0: cts[5]+=1

for d,a,B,m,n,c in product((3,5,11),(1,2,7),(-13,13),(17*19,19*23),(-7,-1,2,6),(-17,8)):
    M=a*B*m
    if gcd(d,M)>1: continue
    left=F(n*c*pow(M,-1,d),d)
    # For negative M use its signed denominator, with an ordinary representative.
    right=-F(n*c*pow(d,-1,abs(M)),M)+F(n*c,d*M)
    assert (left-right).denominator==1
    cts[6]+=1
    # Exact c=g*u completion condition at an arbitrary integer ell.
    for g,w,v,ell in product((1,2,7),(3,5,11),(-4,3),(0,1,-2)):
        if gcd(w,M)>1: continue
        r=n*c*g*pow(d,-1,abs(M))-v*c*g*pow(w,-1,abs(M))-ell
        raw=c*g*(n*w-v*d)-ell*d*w
        assert (r%m==0)==(raw%m==0)
        cts[7]+=1

mx=F(-20)
for z,s,q in product(*[(F(a),F(b)) for a,b in (
     ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'))]):
    for beta in (F('.2899'),F('.2903')):
        mx=max(mx,2*z-3*s/2-q+max(beta,z))
        cts[8]+=1
assert mx==F('-.141835')
assert all(cts)
print("finite checks",cts)
print("exact off-to-natural corner",float(mx))
