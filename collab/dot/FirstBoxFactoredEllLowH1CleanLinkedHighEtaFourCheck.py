#!/usr/bin/env python3
"""Shared four-slot carrier, exact missing-zero expansion and budget."""
from fractions import Fraction as F
from itertools import product
from math import gcd

counts=[0]*8
m=(23,29,31,37)

for d,l,n,T,j,si in product((7,12,17,19),(-11,-3,1,2,9),(-11,-6,1,3,7,18),
                              range(7),(-4,-1,0,3),m):
    if gcd(d*l,si)>1: continue
    g=n*pow(d*l,-1,si)%si
    y=(T*pow(si,-1,d))%d+d*j
    assert (si*y+d*g-T)%d==0
    a=(si*y+d*g-T)//d
    carrier=l*(T+d*a)-n
    assert carrier%si==0
    assert y==(T+d*a-d*g)//si
    counts[0]+=1
    if n%l:
        assert carrier
        counts[1]+=1
    elif not carrier:
        assert n==l*(T+d*a)
        counts[2]+=1
    if y<0: counts[3]+=1

# Check all sixteen restoration choices; base domain contains both digit signs.
for k in product((-2,0,1),repeat=4):
    z=[i for i in range(4) if k[i]==0]
    mask=sum((-1)**len(ss) for ss in (
        tuple(z[i] for i in range(len(z)) if (choice>>i)&1)
        for choice in range(1<<len(z))))
    assert mask==int(not z)
    counts[4]+=1

# Restored-zero masses never exceed the non-masked four-slot envelope.
for S,K,H in product((100,117),(10,14),(15,21)):
    L=F(S,K)
    heights=(K,K,H,H)
    for mask in range(16):
        mass=F(1)
        for i in range(4):
            mass*=S if (mask>>i)&1 else L*heights[i]
        assert mass<=S**4*F(H**2,K**2)
        counts[5]+=1

main=[]
ell_exception=[]
for n,s,q,b,g,h in product(*[(F(a),F(b)) for a,b in (
        ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
        ('.2899','.2903'),('0','.00275'),('0','.0230'))]):
    k=n+q+s-1
    main.append(-b/2-s/4)
    ell_exception.append(h+b+3*k-2*s-(n-g))
    for j,N0 in ((F('.0410'),F('.3460')),(F(0),F('.4280')),
                  (F('.0550'),F('.3180')),(F('.0550'),F('.30'))):
        assert N0+2*j<=F('.4280')
        assert main[-1]+j+N0/2<=F('-.0059225')
        counts[6]+=1
    counts[7]+=1

assert max(main)==F('-.2199225') and max(ell_exception)==F('-.116165')
assert all(counts)
print("signed four-slot carrier, zero IE and exponent checks",counts)
print("relative power and exceptional extra slack",-.0059225,float(max(ell_exception)))
