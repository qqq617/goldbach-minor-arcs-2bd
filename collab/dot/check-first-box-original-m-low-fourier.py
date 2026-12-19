from fractions import Fraction as Q
from itertools import product
from math import gcd
from cmath import exp, pi

frame=[(".14995",".15005"),(".25995",".26005"),(".49995",".5"),(".06245",".0625")]
K=Q(".101750")
rows=[]
for x,y,P,e in product(*(tuple(map(Q,r)) for r in frame)):
    q=P+e; h=K+q+x+y-1
    rows.append((h,4*h+q-y-4*x,5*h+3*x-q-y,1-x-y-q))
assert tuple(max(a[j] for a in rows) for j in range(3))==tuple(map(Q,(".074350","-.000350","-.000650")))
assert min(a[3] for a in rows)==Q(".0274")
assert Q(".4101")+Q(3,2)*K==Q(".562725")

for L in (7,8,11,12):
    a=[(n%3-1)+1j*(n%4-2) if 2<=n<=4 else 0 for n in range(L)]
    h=[sum(a[n]*exp(2j*pi*n*k/L) for n in range(L))/L for k in range(L)]
    assert abs(sum(abs(u)**2 for u in h)-sum(abs(u)**2 for u in a)/L)<1e-10
    for n in range(L):
        assert abs(sum(h[k]*exp(-2j*pi*n*k/L) for k in range(L))-a[n])<1e-10
count=0
for X,Y,C,A,nu in product((3,5,7),(11,13,17),(77,91,143,221),(2,19,23),(-9,-1,1,7)):
    U=X*Y
    if gcd(U,C)>1 or gcd(A,C)>1: continue
    k=(A*pow(C,-1,U))%U
    x=(-A)*pow(Y,-1,C)%C
    assert (-A)*pow(x,-1,C)%C==Y
    assert (Q(nu*k,U)-Q(nu*A,U*C)-Q(nu*x*pow(X,-1,C),C)).denominator==1
    count+=1
print(len(rows),"exact corners;",count,"signed reciprocity records")
