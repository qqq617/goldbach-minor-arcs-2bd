#!/usr/bin/env python3
from fractions import Fraction as Q
from collections import Counter
from itertools import product
from math import gcd

records=0
degrees=0
injectivity=0
for u,r in product((12,15,16,19,21),(29,31,37)):
    if gcd(u,r)!=1: continue
    P=[p for p in (31,37,41,43,47,53,59,61) if p!=r and gcd(p,u*r)==1]
    D=(-5,-4,-3,-2,-1,1,2,3,4,5)
    rows=[(p,a,a*pow(p,-1,u)%u,a*pow(p,-1,r)%r) for p,a in product(P,D)]
    for eta in range(u):
        left=Counter(); right=Counter()
        for p,a,x,nu in rows:
            c=(x-eta)%u
            k=gcd(c,u)
            for q,b,y,nup in rows:
                if (x-y)%u!=eta:continue
                assert c*q%u==b%u and gcd(b,u)==k<=max(map(abs,D))
                assert gcd(c//k,u//k)==1
                assert q%(u//k)==(b//k)*pow(c//k,-1,u//k)%(u//k)
                left[nu]+=1;right[nup]+=1;records+=1
        assert sum(left.values())==sum(right.values())
        degrees+=len(left)+len(right)
    for l in range(1,7):
        seen=set()
        for g in range(1,5):
            dd=u-l*g
            if dd not in (7,11,13,17,19) or dd<=max(g,l):continue
            y=g*pow(dd,-1,r)%r
            assert y and y not in seen
            seen.add(y);injectivity+=1
boxes=tuple(product((Q('.28995'),Q('.29005')),
                    (Q('.29989'),Q('.300185')),
                    (Q('.5624'),Q('.5625'))))
assert max(s+3*q-2 for z,s,q in boxes)==Q('-.012315')
assert max(Q('.012')+s+3*q-2 for z,s,q in boxes)==Q('-.000315')
print(records,'composite-u digit records;',degrees,'row/column degree buckets;',
      injectivity,'true-left injectivity tests;',len(boxes),'exact corners')
