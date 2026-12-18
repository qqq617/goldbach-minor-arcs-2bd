#!/usr/bin/env python3
from itertools import product
from math import gcd
M=1_000_000
rows=[(0,41000,None,-98000),(1,78000,None,-109040),
      (0,0,282000,-102480),(1,0,393000,-69360)]
for i,x,v0,want in rows:
    E=[]
    for s,g in product((147645,147655),(27200,28250)):
        k=3*s
        v=g+(2+i)*s if v0 is None else v0
        q=(4+i)*s
        d=(5+i)*s+g-k-v
        assert 2*q>M+s
        assert (6*s-M)//2+10000<0
        assert 4*x+2*d-2*(q-k)-(2*q-s-M)<0
        E.append(64*(6*s-M-d)+128*(10000-x)+7*M
                 +16*max(0,4*v+s-2*q))
    assert max(E)==want and max(E)<0,(i,x,v0,max(E),want)
    print(i,x,v0,max(E))
# Compact inducing ratio and product in a cyclic character group of order p-1.
for p,bnd in [(11,5),(13,4),(17,8),(31,6)]:
    m=p-1
    for central in range(1,m):
        pairs=[(a,b) for a,b in product(range(1,m),repeat=2)
               if (a+b)%m==central]
        byratio={}
        for a,b in pairs:
            r=(a-b)%m
            if m//gcd(r,m)>bnd: continue
            byratio[r]=byratio.get(r,0)+1
        assert max(byratio.values(),default=0)<=2
print("Exact sparse ratio corners and square-root fibres.")
