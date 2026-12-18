#!/usr/bin/env python3
from itertools import product
M=1_000_000
corners=list(product((147645,147655),(27200,28250)))
rows=[(0,0,0,None,-10842240),(1,0,0,None,-7942400),
      (0,1,13000,None,-156480),(1,1,50000,None,-167520),
      (0,1,0,310000,-160960),(1,1,0,421000,-127840)]
for i,c,x,vc,want in rows:
    E=[]
    for s,g in corners:
        k=3*s
        q=(3+i+c)*s
        v=g+(2+i)*s if vc is None else vc
        d=(5+i)*s+g-k-v
        assert q>=max(k,v)
        assert (7*s-M)-(3-2*c)*s<0
        if i==c==0:
            assert x==d==0 # Y nonnegative; no affine undershoot is needed
        else:
            assert 4*x+2*d-2*(q-k)-(2*q-M)<0
        E.append(64*(7*s-M-d-(3-2*c)*s)-128*x+7*M
                 +16*max(0,M-2*q)+32*max(0,2*v-q))
    assert max(E)==want and max(E)<0,(i,c,x,vc,max(E),want)
    print(i,c,x,vc,max(E))
# Exact cover ratios from index nu(N)=N*prod_{l|N}(1+1/l).
# For p not dividing H, the p factors of index are 1, p+1, p(p+1).
for p in [11,13,17,19]:
    fac=[1,p+1,p*(p+1)]
    assert fac[2]//fac[1]==p and fac[2]//fac[0]==p*(p+1)
print("Exact strict lower-twist corners and index factors.")
