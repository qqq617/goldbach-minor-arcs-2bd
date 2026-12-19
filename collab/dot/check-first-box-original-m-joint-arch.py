from fractions import Fraction as Q
from itertools import product
from math import gcd
r=[(".14995",".15005"),(".25995",".26005"),(".49995",".50000"),(".06245",".06250")]
k=Q(".234000")
rows=[]
for x,y,P,e in product(*(tuple(map(Q,u)) for u in r)):
    q=P+e; n=x+y; z=1-n; h=k+q-z
    assert k<q and k<z and h<q and 3*n>2*q
    assert h<=2*q-z
    rows.append((k/4+q/2+n-Q(3,4),n+3*k/2))
assert tuple(max(v[i] for v in rows) for i in range(2))==(Q("-.000150"),Q(".761100"))

# Finite gcd classes, exact primitive samples and arithmetic aliases.
# All A-roots used here are invertible at the corresponding true c.
rec=0
for A in (101,103,107,109):
    for g in range(1,11):
        seen=set()
        for c in range(41,91):
            if gcd(A,c)!=1: continue
            for nu in range(1,21):
                if gcd(c,nu)!=g: continue
                d,m=c//g,nu//g
                x=-A*m%d
                assert gcd(x,d)==1
                assert (-x*pow(A,-1,d))%d==m
                assert (d,x) not in seen
                seen.add((d,x))
                assert Q(nu,c)==Q(m,d)
                rec+=1

# Compare scaled rank-one versus rank-two buckets in exact integer data.
candidates=0
for C,M,J,g in product((40,80,130),(400,800,2600),(9,30,60),(1,2,5)):
    rad=Q(C,g); width=rad/M
    for t0 in (Q(J,M),Q(J+1,M),Q(3,17)):
        pts=[(a,b) for a in range(1,int(rad)+1)
             for b in range(1,1+int(t0*a+width))
             if gcd(a,b)==1 and abs(b-t0*a)<=width]
        rank2=any(a*d-b*c for (a,b),(c,d) in product(pts,pts))
        if not rank2: assert len(pts)<=1
        assert len(pts)<=8*(1+rad*width)
        candidates+=len(pts)
print(len(rows),"exact corners;",rec,"gcd samples;",candidates,"primitive bucket records")
