#!/usr/bin/env python3
"""Exact heterogeneous stack trace identities and PSD contractions."""
from fractions import Fraction as Q
from itertools import cycle
def tr(a): return sum(a[i][i] for i in range(len(a)))
def adj(a):return list(map(list,zip(*a)))
def mul(a,b):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def add(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def hst(ls):return [sum(rs,[]) for rs in zip(*ls)]
def vst(ls):return sum(ls,[])
def bdiag(ls):
    out=[]
    for j,a in enumerate(ls):
        for r in a:out.append([Q(0)]*(j*len(r))+r+[Q(0)]*((len(ls)-j-1)*len(r)))
    return out
def trace4(a,b,c,d):return tr(mul(mul(a,b),mul(c,d)))
def matrix(a,b,k):return [[Q(((i+1)*(j+2)*(k+1)+k+j)%11-4) for j in range(b)]for i in range(a)]
for s in range(1,6):
    A=[matrix(2,3,i) for i in range(s)]
    B=[matrix(3,2,i+2) for i in range(s)]
    C=[matrix(2,3,i+4) for i in range(s)]
    D=[matrix(3,2,i+6) for i in range(s)]
    assert trace4(hst(A),bdiag(B),vst(C),D[0])==sum(trace4(a,b,c,D[0])for a,b,c in zip(A,B,C))
    assert trace4(hst(A),bdiag(B),bdiag(C),vst(D))==sum(trace4(a,b,c,d)for a,b,c,d in zip(A,B,C,D))
    P=[[Q(1,2)]*2 for _ in range(2)]
    R=[[Q(int(i==j))-Q(1,3)for j in range(3)]for i in range(3)]
    upper=[[Q(0)]*2 for _ in range(2)]
    lower=[[Q(0)]*2 for _ in range(2)]
    for a in A:
        pa=mul(P,a); par=mul(pa,R)
        upper=add(upper,mul(pa,adj(pa)))
        lower=add(lower,mul(par,adj(par)))
    diff=[[x-y for x,y in zip(r,t)]for r,t in zip(upper,lower)]
    assert diff[0][0]>=0 and diff[1][1]>=0 and diff[0][0]*diff[1][1]>=diff[0][1]*diff[1][0]
    assert tr(mul(lower,lower))<=tr(mul(upper,upper))
print("Heterogeneous three- and four-vertex trace stacks and PSD contraction passed")
