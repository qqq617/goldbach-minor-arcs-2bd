"""Check finite spectrum, A-unit reduction, and resonance readbacks."""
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
def rad(A):
    return max(d for d in ds(A) if mu(d))
def ram(d,q):
    return sum(f*mu(d//f) for f in ds(gcd(d,q)))
def smooth_at(m,d):
    while (g:=gcd(m,d))>1:
        m//=g
    return m==1

conv=0
for d,k in product(range(1,38),range(1,61)):
    assert sum(mu(k//ell) for ell in ds(k) if smooth_at(ell,d))==mu(k)*(gcd(k,d)==1)
    conv+=1

spec=0
for J in range(1,19):
    for q in range(1,81):
        g=lambda j: F((-1)**j,1+j%3)
        a=sum(mu(j)*g(j) for j in range(J,2*J+1) if q%j==0)
        b=sum(F(ram(d,q))*sum(F(mu(j),j)*g(j)
              for j in range(J,2*J+1) if j%d==0) for d in range(1,2*J+1))
        assert a==b
        spec+=1

local=0
for A,d,q in product(range(2,26),range(1,45),range(1,35)):
    if gcd(A,q)!=1:
        continue
    if any(A%p==0 and d%(p*p)==0 for p in range(2,7)):
        assert ram(d,q)==0
    if mu(d):
        a=gcd(d,rad(A))
        b=d//a
        assert gcd(A,b)==1 and ram(d,q)==mu(a)*ram(b,q)
        local+=1

mean=0
for A,b,v in product(range(2,16),range(1,13),range(1,11)):
    if gcd(A,b)!=1:
        continue
    q0,U0,r=3,5,2
    gate=lambda ell: gcd(q0-v*ell,A)==1 and gcd(U0+r*ell,A)==1
    true=sum(ram(b,q0-v*ell) for ell in range(b*rad(A)) if gate(ell))
    rhs=(b*ram(b,q0) if v%b==0 else 0)*sum(gate(ell) for ell in range(rad(A)))
    assert true==rhs
    mean+=1

assert F(".005000")-F(".002620")==F(".002380")
assert F(".001300")-2*F(".000100")==F(".001100")
assert F(".001000")/2==F(".000500")
assert F(".001100")/2==F(".000550")
assert F(".000100")/2==F(".000050")
print(f"{conv} inversion checks; {spec} spectra; {local} A-local returns; {mean} CRT means")
