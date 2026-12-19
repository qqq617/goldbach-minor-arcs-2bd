#!/usr/bin/env python3
"""Three actual prime directions, true varying last-prime AP, and corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def divs(m):return [d for d in range(1,m+1) if m%d==0]
def ap_in(A,B,M,r,g):
    h=(r//g)*pow(A//g,-1,M//g)%(M//g)
    return (B-h)//(M//g)-(-1-h)//(M//g)

unique=active=AP=weights=0
for N,f in ((385,6),(1001,6),(1001,10),(715,6),(455,6)):
    assert gcd(N,f)==1
    ps=[p for p in (5,7,11,13) if N%p==0]
    assert len(ps)==3
    for z in range(-N,N+1):
        rays=[(r,x) for r in range(-8,9) for x in range(1,10)
              if gcd(r,x)==1 and all((r+f*x*z)%p==0 for p in ps)]
        assert len(rays)<=1
        unique+=1
        active+=len(rays)

for M in (7,10,21,28,42,55,77,91,143):
    for U,B,Y,V in product((1,2,3,5,7),(10,24,55),(3,8,12),(-11,-3,1,7,13)):
        if gcd(U,M)>1:continue
        n=0
        for y in range(-Y,Y+1):
            if not y:continue
            A=U*y;g=gcd(y,M)
            k=sum(1 for p in range(B+1) if (A*p-V)%M==0)
            if V%g:
                assert k==0
            else:
                assert k==ap_in(A,B,M,V,g)
                assert k<=1+F(B*g,M)
            n+=k
            AP+=1
        assert n<=sum((F(2*Y,g)*(1+F(B*g,M)) for g in divs(M)),F(0))
        weights+=1

for ET,mu,f in ((F('1.3580'),F('.0080'),F('.1400')),
                (F('1.3400'),F('.0130'),F('.1410'))):
    if ET+2*mu>=F('1.3655'):
        assert 5*F('.300185') < f+ET+2*mu
ETr=2*F('.0085')+2*F('.290300')+2*F('.300185')
assert ETr==F('1.197970')
for C,x,y in (('.6700','-.0057100','-.0084725'),
              ('.670110','-.0056825','-.0084450')):
    z=F(C)+ETr-7*F('.299890');front=F('.1543425')
    assert front-F('.1400')/4+(z+F('.0210')-F('.289950'))/4==F(x)
    assert front-3*F('.1400')/4+z/4==F(y)
print(unique,active,AP,weights)
