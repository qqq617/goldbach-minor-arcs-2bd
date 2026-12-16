#!/usr/bin/env python3
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product

def E(n,q): return exp(2j*pi*(n%q)/q)
u=11
A=9
units=tuple(range(1,u))
log={pow(2,i,u):i for i in range(u-1)}
chi=lambda k,x: E(k*log[x%u],u-1) if x%u else 0
lh={1:2,-2:3,4:1}
P=sum(lh.values())
f={x:sum(w*E(-A*x*pow(l%u,-1,u),u) for l,w in lh.items())+P/(u-1) for x in units}
assert abs(sum(f.values()))<1e-10
for k in range(1,u-1):
    lhs=sum(f[x]*chi(k,x).conjugate() for x in units)/(u-1)
    gauss=sum(chi(k,x).conjugate()*E(x,u) for x in units)
    rhs=gauss*chi(k,-A)*sum(w*chi(k,l).conjugate() for l,w in lh.items())/(u-1)
    assert abs(lhs-rhs)<1e-10

r1={13:1+2j,17:-2+1j,19:3j}
r2={23:2-1j,29:1-1j,31:2+3j}
pairs=[(p*q,a*b) for p,a in r1.items() for q,b in r2.items()]
assert len({m for m,_ in pairs})==len(pairs)
a=sum(abs(sum(w*chi(k,m) for m,w in pairs))**2 for k in range(u-1))/(u-1)
b=sum(w*v.conjugate() for m,w in pairs for n,v in pairs if (m-n)%u==0)
assert abs(a-b)<1e-9

Z=[F('0.28995'),F('0.29005')]
S=[F('0.29989'),F('0.300185')]
Q=[F('0.5624'),F('0.5625')]
rows=[]
for z,s,q in product(Z,S,Q):
    h=z+s+q-1
    rows.append((z+2*h-2*s,s-z-h,z/2+s/2+2*q-F(3,2)))
out=tuple(max(r[i] for r in rows) for i in range(3))
assert out==(F('-.00485'),F('-.14230'),F('-.0798825'))
assert out[2]+F('.079')==F('-.0008825')
print('inverse-row short outer frequency: character and product buckets verified')
print('power maxima',tuple(float(x) for x in out), 'short cut', float(out[2]+F('.079')))


