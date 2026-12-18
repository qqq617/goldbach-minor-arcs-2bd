#!/usr/bin/env python3
"""Exact joint-reduction IE, readback, old factor and medium d native corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def rad(n):
    return prod(p for p in divisors(n)[1:] if len(divisors(p))==2)

def mu(n):
    rr=rad(n)
    if rr!=n: return 0
    return (-1)**sum(len(divisors(p))==2 for p in divisors(n)[1:])

def phi(n):
    return n*prod(F(p-1,p) for p in divisors(rad(n))[1:] if len(divisors(p))==2)

L=31*37 # cheap finite totient toy; four-prime readback is separate.
reductions=0
for d,g,v1 in product(range(1,18),range(1,12),range(1,13)):
    if gcd(d*g,L)!=1: continue
    v=g*v1
    fac=phi(L*d*v)/(d*phi(L*v))*phi(L*v)/(g*phi(L*v1))
    rhs=F(phi(d*g*v1),d*g*phi(v1))
    expanded=sum(F(mu(e),e)*sum(mu(f) for f in divisors(e) if v1%f==0) for e in divisors(d*g))
    assert fac==rhs==expanded
    assert sum(mu(g0) for g0 in divisors(rad(35)) if v1%g0==0)==int(gcd(35,v1)==1)
    reductions+=1

B,C=43*47,53*59
readbacks=0
for gg,wh,a,b,n in product((1,3,17), (1,5), (1,7),(1,11,13),(1,2,19)):
    cst=gg*wh*a*b*n
    assert gcd(cst,C)==1
    roots=[]
    for h in range(-50,51):
        dd=B*h*pow(cst,-1,C)%C
        assert (dd*cst-B*h)%C==0
        roots.append(dd)
        readbacks+=1
    assert len(set(roots))==len(roots)
    for lo,hi in ((1,1700),(1,12000),(1300,13000)):
        for dd in roots:
            hits=sum(lo<=dd+j*C<=hi for j in range(7))
            assert hits<=1+(hi-lo)//C

old=0
for L0,f,f0A,R,h,w,wA in product((30,210),(1,3,17),(1,7,13),(1,2,6,21,77),(1,2,7),(1,2,3,7,21,77),(1,7,13)):
    if R%h or R%w or w%wA or f0A%wA: continue
    w0=w//wA
    q=L0*f*f0A
    for fixedsqrt,endlength in ((11,19),(30,10000)):
        # Absorb sqrt(f0A) by f0A; give a slightly larger rational test expression.
        y=F(fixedsqrt,f*L0)
        z=F(endlength,q)
        expr=F(w,R**2)*(1+R*y/wA)*(1+R*z/(h*w0))
        assert expr <= (1+F(fixedsqrt,L0))*(1+F(endlength,L0))
        old+=1

rho=201600
out=[]
for s,g in product((147645,147655),(27200,28250)):
    base=F(7*s-1000000-g,2)
    # D0-dependent leading factor decreases to its GS/C baseline.
    Q=F(max(g+s-rho,g-s),2)
    E=base+Q+F(max(0,3*s-g-2*rho),2)
    native=4*(1492+E/2)
    assert native.denominator==1 and native<0
    out.append(native)
assert max(out)==-1827
print(reductions, "exact lift/IE triples;",readbacks,"affine readbacks;",old,
      "old factor tests; worst native",max(out),"/4000000.")
