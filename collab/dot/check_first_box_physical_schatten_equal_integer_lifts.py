#!/usr/bin/env python3
"""Finite native D8 lifts, exact projector graph contractions, and inverse locks."""
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd
from random import Random

def mul(A,B):
    return [[sum((a*b for a,b in zip(row,col)),F(0)) for col in zip(*B)] for row in A]
def tr(A):return sum(A[i][i] for i in range(len(A)))
def transpose(A):return list(map(list,zip(*A)))
def proj(n):return [[F(int(i==j))-F(1,n) for j in range(n)] for i in range(n)]
def mm(*v):
    cur=v[0]
    for A in v[1:]:cur=mul(cur,A)
    return cur
def outer(a,b):return [[x*y for y in b] for x in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))

# Exact contraction of point tensors through BOTH true unit projectors.
rng=Random(831316)
n0=0
for u,r in ((5,7),(7,11),(3,5)):
    P,Q=proj(u-1),proj(r-1)
    for _ in range(80):
        xs=[rng.randrange(u-1) for _ in range(4)]
        ys=[rng.randrange(r-1) for _ in range(4)]
        A=[outer(P[x],Q[y]) for x,y in zip(xs,ys)]
        T=tr(mm(A[0],transpose(A[1]),A[2],transpose(A[3])))
        desired=P[xs[0]][xs[3]]*P[xs[2]][xs[1]]*Q[ys[0]][ys[1]]*Q[ys[2]][ys[3]]
        assert T==desired
        # Independent adjacent and opposite equality components.
        for mode in ("adjacent", "opposite"):
            x,x2=xs[:2]; y,y2=ys[:2]
            if mode=="adjacent":
                a,b=outer(P[x],Q[y]),outer(P[x2],Q[y2])
                assert tr(mm(a,transpose(a),b,transpose(b)))==P[x][x2]**2*Q[y][y]*Q[y2][y2]
            else:
                a,b=outer(P[x],Q[y]),outer(P[x2],Q[y2])
                assert tr(mm(a,transpose(b),a,transpose(b)))==P[x][x2]**2*Q[y][y2]**2
        n0+=1
for P in (proj(2),proj(4),proj(6),proj(10)):
    for i,row in enumerate(P):
        assert sum(x*x for x in row)==P[i][i]<=1
print("exact true-projector matrix tests:",n0)

def allmatch(slots):
    if not slots:
        yield ()
    else:
        i,*rest=slots
        for tail in allmatch(rest):yield tail
        for j in rest:
            if i//2==j//2:continue
            for tail in allmatch([z for z in rest if z!=j]):yield ((i,j),*tail)

n1=0
for mt in allmatch(list(range(8))):
    adj={i:[] for i in range(4)}
    for i,j in mt: adj[i//2].append(j//2);adj[j//2].append(i//2)
    seen=set()
    for i in range(4):
        if i in seen:continue
        queue=[i];comp=set()
        while queue:
            j=queue.pop()
            if j in comp:continue
            comp.add(j);queue+=adj[j]
        seen|=comp
        k=len(comp);m=sum(len(adj[j]) for j in comp)//2
        assert all(len(adj[j])<=2 for j in comp)
        assert m in (k-1,k) and 2*k-2*m in (0,2)
        if k==1:assert m==0
    n1+=1
print("raw-slot matchings / all component families:",n1)

# For sign convention n=p h, all unit x lift equivalences and d inverse locks.
pr=[11,13,17,19,23,29,31]
n2=0
for c in (35,77,95,119,143,187):
    ps=[p for p in pr if gcd(p,c)==1]
    for p,q in combinations(ps,2):
        for X in range(1,c):
            if gcd(X,c)>1:continue
            for jp,jq in product((-1,0,1),repeat=2):
                h=(X*pow(p,-1,c))%c+jp*c
                hh=(X*pow(q,-1,c))%c+jq*c
                n=p*h
                dd=(n-q*hh)//c
                assert n-q*hh==c*dd and n%c==X
                if not dd or abs(dd)>=min(p,q):continue
                b=(dd*pow(p,-1,q))%q
                b=b-q if 2*b>q else b
                a=(b*p-dd)//q
                assert b and b*p-a*q==dd and (h-c*b)%q==0
                if abs(h)<c:assert h!=c*b
                n2+=1
print("signed short physical lifts and inverse identities:",n2)
