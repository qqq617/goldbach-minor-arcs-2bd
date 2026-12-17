#!/usr/bin/env python3
"""Exact Bernoulli expectation, signed coefficients, and contractive interpolation."""
from fractions import Fraction as Q
from itertools import product
from random import Random
r=Random(24)
def trans(a): return [list(x) for x in zip(*a)]
def mult(a,b): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def add(a,b): return [[x+y for x,y in zip(xr,yr)] for xr,yr in zip(a,b)]
def tr(a): return sum(a[i][i] for i in range(len(a)))
def zero(): return [[Q(0)]*3 for _ in range(2)]
def s4(a):
    g=mult(a,trans(a))
    return tr(mult(g,g))
def polyadd(a,b,scale=1): return [a[i]+scale*b[i] for i in range(9)]
def polymul_linear(a,x):
    return [-x*a[0]]+[a[i-1]-x*a[i] for i in range(1,9)]
def interp(xs,ys):
    result=[Q(0)]*9
    for i,x in enumerate(xs):
        z=[Q(1)]+[Q(0)]*8; den=Q(1)
        for j,w in enumerate(xs):
            if i==j:continue
            z=polymul_linear(z,w); den*=x-w
        result=polyadd(result,z,ys[i]/den)
    return result
def expected(values,t):
    return sum(t**m*(1-t)**(8-m)*a for m,a in values)
pairs=[(i,(i+j)%8) for i in range(8) for j in (1,3)]
support=[(1<<p)|(1<<q) for p,q in pairs]
A=[[[Q(r.randint(-3,3)) for _ in range(3)] for _ in range(2)] for _ in pairs]
L=[[Q(1,2)]*2 for _ in range(2)]
R=[[Q(int(i==j),1)-Q(1,3) for j in range(3)] for i in range(3)]
assert mult(L,L)==L and mult(R,R)==R
PA=[mult(mult(L,a),R) for a in A]
values=[]; pvalues=[]
for mask in range(1<<8):
    m=mask.bit_count()
    a=zero();pa=zero()
    for i,s in enumerate(support):
        if mask&s==s:
            a=add(a,A[i]);pa=add(pa,PA[i])
    values.append((m,s4(a)));pvalues.append((m,s4(pa)))
    assert 0<=pvalues[-1][1]<=values[-1][1]
# Count actual ordered quartets of corners rather than use subset inversion.
prod={(i,j): mult(PA[i],trans(PA[j])) for i,j in product(range(len(A)),repeat=2)}
coeff=[Q(0)]*9
for i,j,k,l in product(range(len(A)),repeat=4):
    J=(support[i]|support[j]|support[k]|support[l]).bit_count()
    coeff[J]+=tr(mult(prod[i,j],prod[k,l]))
assert coeff[7] and coeff[8]
b=Q(1,13); nodes=[Q(i,8) for i in range(9)]
ys=[expected(pvalues,b*x) for x in nodes]
assert all(y<=expected(values,b*x) for x,y in zip(nodes,ys))
assert interp(nodes,ys)==[c*b**j for j,c in enumerate(coeff)]
print("256 contractions, 65,536 slot quartets, exact Bernoulli expectation and degree-8 interpolation passed")
