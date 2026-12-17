#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from random import Random
from math import gcd
rng=Random(187517)
u=43;checks=0;double=0
for d,e in [(19,23),(23,29),(31,37)]:
    for r,p in [(47,53),(59,61),(67,71)]:
        for g,h,a,b in product(range(1,5),range(1,5),range(-6,7),range(-6,7)):
            if not(a and b): continue
            W=g*e*a-h*d*b
            assert W
            if W%r: continue
            k=W//r;c=u*r
            assert k and gcd(k,u)==1
            before=F((2*W*pow(d*e*p,-1,c))%c,c)
            after=F((2*k*pow(d*e*p,-1,u))%u,u)
            assert (before-after).denominator==1
            G0=gcd(g,h)
            assert gcd(g*e//G0,h*d//G0)==1 and k%G0==0
            if W%p==0:
                assert abs(W)<p*r and W==0
                double+=1
            checks+=1
assert checks and double==0

rows=((5,2),(7,2));ps=(13,17); r=19; digs=(-2,-1,1,2)
atoms={(i,j,a):rng.choice((-1,1,1j,-1j)) for i,j,a in product(range(2),range(2),digs)}
cyc=((0,0,0),(1,0,1),(1,1,0),(2,1,1),(2,2,0),(0,2,1))
def lab(i,j,a):
    d,g=rows[i];p=ps[j]
    return (a*pow(p,-1,d)%d,a*pow(p,-1,r)%r,
            a*g*pow(d,-1,p)%p,a*g*pow(d,-1,r)%r)
def table(ld,lr,rp,rr):
    out={}
    for i,j,a in atoms:
        s,v,t,w=lab(i,j,a)
        key=((i,s if ld else None,v if lr else None),(j,t if rp else None,w if rr else None))
        out[key]=out.get(key,0)+atoms[i,j,a]
    return out
mat={(a,b,c,d):table(a,b,c,d) for a,b,c,d in product(range(2),repeat=4)}
def trace_sparse(mask):
    mats=[]
    for i,j,adj in cyc:
        key=tuple(int(bool(mask&(1<<b))) for b in [i,3+i,6+j,9+j])
        m=mat[key]
        mats.append({(y,x):z.conjugate() for (x,y),z in m.items()} if adj else m)
    out=mats[0]
    for w in mats[1:]:
        nxt={}
        for (a,b),z in out.items():
            for (c,d),x in w.items():
                if b==c: nxt[a,d]=nxt.get((a,d),0)+z*x
        out=nxt
    return sum(z for (a,b),z in out.items() if a==b)
direct=[0j]*4096
for arows in product(range(2),repeat=3):
    for acols in product(range(2),repeat=3):
        for dd in product(digs,repeat=6):
            lists=[[] for _ in range(12)]; z=1
            for h,(i,j,adj) in enumerate(cyc):
                s,v,t,w=lab(arows[i],acols[j],dd[h])
                lists[i].append(s);lists[3+i].append(v);lists[6+j].append(t);lists[9+j].append(w)
                y=atoms[arows[i],acols[j],dd[h]]
                z*=y.conjugate() if adj else y
            mask=sum(1<<i for i,(a,b) in enumerate(lists) if a==b)
            direct[mask]+=z
# Superset-sum transform for the direct equality constraints.
for i in range(12):
    for m in range(4096):
        if not(m&(1<<i)): direct[m]+=direct[m|1<<i]
for k in range(4096):
    assert trace_sparse(k)==direct[k]

corners=list(product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))))
h=lambda n,s,q:n+s+q-1
f=lambda n,s,q:n+s-q
cases=(lambda n,s,q:5*h(n,s,q)-n-2*s,lambda n,s,q:s-2*h(n,s,q),
       lambda n,s,q:2*f(n,s,q)+3*h(n,s,q)-2*n,
       lambda n,s,q:3*h(n,s,q)-2*n,lambda n,s,q:3*h(n,s,q)-2*s)
assert [max(case(*x) for x in corners) for case in cases]==list(map(F,('-.126745','-.004590','-.066425','-.121895','-.142165')))
print(checks,'right-r exact phase tests; all 4096 heterogeneous selector traces and corners pass.')
