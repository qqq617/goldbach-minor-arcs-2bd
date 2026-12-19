"""Exact two-form CRT counts and local harmonic-center convolution checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def ds(n):
    return [d for d in range(1,n+1) if n%d==0]
def mu(n):
    s=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0:
                return 0
            s=-s
        p+=1
    return -s if n>1 else s
def phi(n):
    return sum(gcd(n,k)==1 for k in range(n))
def hA(n,A):
    v=F(1)
    p=2
    while p<=n:
        pk=1
        while n%p==0:
            n//=p
            pk*=p
        if pk>1:
            v*=F(1,pk) if A%p==0 else F(-1,pk*(p-1))
        p+=1
    return v

crt=norm=center=0
for A,q,m in product(range(7,34),range(2,15),range(2,11)):
    if gcd(q,m)!=1 or gcd(A,q*m)!=1:
        continue
    u0=A*pow(m,-1,q)%q
    c0=(A-u0*m)//q
    ps=[p for p in (3,5,7) if (2*A*q*m)%p]
    for bits in product((0,1),repeat=len(ps)):
        d=1
        for z,p in zip(bits,ps):
            if z:
                d*=p
        n=sum((u0+q*k)*(c0-m*k)%d==0 for k in range(d))
        assert n==2**sum(bits)
        crt+=1
for A,j in product(range(2,30),range(1,75)):
    got=sum(F(mu(d),d)*hA(j//d,A) for d in ds(j))
    assert got==F(mu(j)*(gcd(j,A)==1),phi(j))
    norm+=1
for n,c,e in product(range(1,22),range(2,18),range(2,16)):
    if gcd(n*c,e)!=1:
        continue
    assert F(gcd(n,c*e)==1,phi(c*e))==F(gcd(n,c)==1,phi(c)*phi(e))
    center+=1
assert F(".589900")-F(".500050")==F(".089850")
assert 10*F(".001000")<F(".089850")
print(f"{crt} two-form CRT boxes; {norm} center convolution rows; {center} full-center identities")
