#!/usr/bin/env python3
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random
from collections import defaultdict

RNG=Random(478)
def vp(n,p):
    if not n:return 80
    j=0
    while n%p==0:n//=p; j+=1
    return j

def canon(lst):
    tab=defaultdict(int)
    for sign,m,x,y,flag,k in lst:
        tab[m,x,y,flag,k]+=sign
    return [(sg,*a) for a,sg in tab.items() if sg]

def move(terms,r,c,t,sg=1):
    return [(sg*s,r*b,x*(c if t==0 else 1),y*(c if t==1 else 1),j,u)
            for s,b,x,y,j,u in terms]

def one(p,e,u,t):
    if e<0:return []
    if not u:return [(1,1,1,1,t,0)]
    if not e:return [(1,1,1,1,t,u)]
    if u==1:
        return canon(move(one(p,e-1,0,t),p,1,t)+
                     move(one(p,e-1,0,t),1,p,t)+
                     move(one(p,e-1,1,1-t),1,p,t,-1))
    m=min(e,u-1)
    vv=[]
    for a in range(m+1):
        vv+=move(one(p,e-m,u-m,t),p**a,p**(m-a),t)
    for a in range(m):
        vv+=move(one(p,e-m-1,u-m-1,t),p**(a+1),p**(m-a),t,-1)
    return canon(vv)

def both(p,e,u,v):
    a=min(u,v)
    if a>e:return []
    return move(one(p,e-a,u-a,0) if u>v else one(p,e-a,v-a,1),p**a,1,0)

def test_leaf(M,p,n,gate):
    a,b,c,d=M
    ans=0
    for sign,rt,c1,c2,t,u in gate:
        if a%c1 or b%c2 or c%(rt*c1) or d%(rt*c2):continue
        det=rt*c1*c2
        assert n%det==0
        aa,bb,cc,dd=a//c1,b//c2,c//(rt*c1),d//(rt*c2)
        assert aa*dd-bb*cc==n//det
        if u:
            assert gcd(n//det,p)==1
            if [cc,dd][t]%p**u:continue
        ans+=sign
    return ans

# B flags are squarefree (v=0 or 1), while actual q1 valuation gates
# may have arbitrary prime-power depth u. With positive determinant
# valuation on this prime, any terminal unramified B flag must
# have consumed this prime in original column 1.
q=0; seen_b=0; both_seen=0
for prime in (2,3,5,7,23):
    for e in range(1,21):
        for u,v in product(range(25),range(2)):
            for sign,r2,c1,c2,target,lev in both(prime,e,u,v):
                q+=1
                if lev and target==1:
                    assert c1%prime==0,(prime,e,u,v,(sign,r2,c1,c2,target,lev))
                    seen_b+=1
                    if u and v:both_seen+=1
# Actual combined marked B/q1 graphs divide the bottom row, exhausting
# the squarefree B flag. They may still introduce alternating B
# intersections at the depth-1 q1 boundary, also requiring col 1.
print(q,seen_b,both_seen)
assert q>20000 and seen_b>100 and both_seen>100

