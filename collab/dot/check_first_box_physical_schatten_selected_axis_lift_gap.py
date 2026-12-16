#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from random import Random

def transpose(A): return list(map(list,zip(*A)))
def mul(A,B): return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return sum(A[i][i] for i in range(len(A)))
def proj(n): return [[F(int(i==j))-F(1,n) for j in range(n)] for i in range(n)]
def norm(A):return sum(x*x for row in A for x in row)
def outer(a,b):return [[x*y for y in b] for x in a]
def mm(*v):
    out=v[0]
    for a in v[1:]:out=mul(out,a)
    return out
rng=Random(1571525)
count=0
for u,r in ((5,7),(7,11),(11,13)):
    c=u*r; P,Q=proj(u-1),proj(r-1)
    for _ in range(8):
        A=rng.randrange(1,c)
        from math import gcd
        if gcd(A,c)>1:continue
        ku=min(3,(u-1)//2)
        ds=[]
        for k in range(-ku,ku+1):
            D=[[F(0) for x in range(u-1)] for y in range(u-1)]
            for x in range(1,u):
                y=rng.randrange(1,r)
                X=(x+u*((y-x)*pow(u,-1,r)%r))*A%c
                Xp=X-r*k
                xp=(x-pow(A,-1,u)*r*k)%u
                assert Xp*pow(A,-1,u)%u==xp and Xp*pow(A,-1,r)%r==y
                if xp==0: continue
                D[x-1][xp-1]=F(rng.randrange(-15,16),7)
                a,b=outer(P[x-1],Q[y-1]),outer(P[xp-1],Q[y-1])
                if count%19==0:
                    M=[[F(rng.randrange(-20,21),7) for yy in range(r-1)] for xx in range(u-1)]
                    N=[[F(rng.randrange(-20,21),7) for yy in range(r-1)] for xx in range(u-1)]
                    M,N=mm(P,M,Q),mm(P,N,Q)
                    assert tr(mm(a,transpose(M),b,transpose(N)))==M[xp-1][y-1]*N[x-1][y-1]
                count+=1
            ds.append(D)
        total=[[sum(D[i][j] for D in ds) for j in range(u-1)] for i in range(u-1)]
        assert norm(total)==sum(norm(D) for D in ds) and norm(mm(P,total,P))<=norm(total)
print("exact selected-axis CRT, shifted projector, disjoint band checks:",count)
cases=[F(".015")/2,(F(".025")+F(".29005")-F(".29989"))/2,F(".157")-F(".29989")/2]
win=F(".01542")
vals=[(2*b,F(4,3)*(b+win/4),b+win/2) for b in cases]
a=[max(t) for t in vals]
assert a==list(map(F,(".01521",".01529",".014765")))
print("worst mixed exact budgets:",[float(x) for x in a])
