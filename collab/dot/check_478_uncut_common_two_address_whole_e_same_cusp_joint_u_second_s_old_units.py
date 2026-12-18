#!/usr/bin/env python3
from itertools import product
from math import gcd
M=1_000_000
# A product on determinant-cleared matrices.
def mul(a,b):
    return tuple(tuple(sum(a[i][j]*b[j][k] for j in range(2))
                       for k in range(2)) for i in range(2))
for p,R0,M0 in product((11,13,17), (3,9,5,25,15), (7,19,21,77)):
    Q0=p*R0
    Q=p*Q0
    if gcd(Q,M0)>1: continue
    a=pow(Q,-1,M0)
    b=(1-Q*a)//M0
    W0=((Q0,-b),(Q0*M0,Q0*p*a))
    W=((Q,-b),(Q*M0,Q*a))
    assert mul(W0,((p,0),(0,1)))==W
    gamma=((p*p*Q0*a+M0*b,(p-1)*b),
           (Q0*M0*(p-1)*a,M0*b+Q0*a))
    assert gamma[0][0]*gamma[1][1]-gamma[0][1]*gamma[1][0]==1
    assert gamma[1][0]%(Q0*M0)==0 and gamma[1][1]%p==1
    assert mul(gamma,W0)==((Q,-b),(Q*M0//p,Q*a//p))

for i,want in ((0,-5579920),(1,-854960)):
    E=[]
    for s,g in product((147645,147655),(27200,28250)):
        k=3*s
        v=g+(2+i)*s
        q=(4+i)*s
        assert q>max(k,v)+s/2
        assert (5*s-M)/2 < -130800
        E.append(64*(5*s-M)+7*M+16*max(0,4*v+s-2*q))
    assert max(E)==want and max(E)<0
    print(i,max(E))
print("Exact s-old both-unit trace scales.")
