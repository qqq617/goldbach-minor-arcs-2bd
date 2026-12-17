#!/usr/bin/env python3
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random
rng=Random(661004)
# Exhaust actual small true-prime right-u locking, both signed digit directions.
right_phase=right_lock=0
for u,r in [(43,59),(47,61),(53,67)]:
    box=[17,19,23,29,31,37,41]
    for g,h,a,b in product(range(1,4),range(1,4),range(-8,9),range(-8,9)):
        if not(a and b): continue
        bins=defaultdict(set)
        for d,e in product(box,repeat=2):
            if d==e: continue
            W=g*e*a-h*d*b
            assert W
            if W%u: continue
            k=W//u
            if k%r==0: continue   # in main ranges |k|<r
            lam=k*pow(d*e,-1,r)%r
            bins[k,lam].add((d,e))
            assert (g*a*e-h*b*d)==u*k
            assert (h*b*d*d+u*k*d-(g*a*k)*pow(lam,-1,r))%r==0
            p=71;c=u*r
            raw=F((2*W*pow(d*e*p,-1,c))%c,c)
            res=F((2*k*pow(d*e*p,-1,r))%r,r)
            assert (raw-res).denominator==1
            right_phase+=1
        assert all(len(v)<=2 for v in bins.values())
        right_lock+=sum(bool(v) for v in bins.values())
# Left-u quadratic k0 and lambda lock at r, true prime p and q.
left_phase=left_lock=0
for u,r in [(17,53),(19,59),(23,67)]:
    box=[31,37,41,43,47,73,79]; d=13;g=2;c=u*r
    for a,b in product(range(-10,11),repeat=2):
        if not(a and b): continue
        bins=defaultdict(set)
        for p,q in product(box,repeat=2):
            if p==q: continue
            W=a*q-b*p
            assert W
            if W%u: continue
            k=W//u
            if k%r==0: continue
            lam=k*pow(p*q,-1,r)%r
            bins[k,lam].add((p%r,q%r))
            assert (lam*b*p*p+lam*u*k*p-a*k)%r==0
            raw=F((2*g*W*pow(p*q*d,-1,c))%c,c)
            res=F((2*g*k*pow(p*q*d,-1,r))%r,r)
            assert (raw-res).denominator==1
            left_phase+=1
        assert all(len(v)<=2 for v in bins.values())
        left_lock+=sum(bool(v) for v in bins.values())

# All 64 matrix shapes, and exact mixed trace selectors with all residue types.
rows=((5,2),(7,3)); ps=(17,19); r=23; u=13; digs=(-2,-1,1,2)
atoms={(i,j,a):rng.choice((-1,1,1j,-1j)) for i,j,a in product(range(2),range(2),digs)}
cyc=((0,0,0),(1,0,1),(1,1,0),(2,1,1),(2,2,0),(0,2,1))
def labels(i,j,a):
    d,g=rows[i];p=ps[j]
    return tuple(a*pow(p,-1,m)%m for m in (d,u,r))+tuple(a*g*pow(d,-1,m)%m for m in (p,u,r))
def build(t):
    M={}
    for i,j,a in atoms:
        ll=labels(i,j,a)
        key=((i,*(ll[k] if t[k] else None for k in range(3))),
             (j,*(ll[k] if t[k] else None for k in range(3,6))))
        M[key]=M.get(key,0)+atoms[i,j,a]
    return M
ms={x:build(x) for x in product(range(2),repeat=6)}
def trace(k):
    chain=[]
    for i,j,adj in cyc:
        bits=[i,i+3,i+6,j+9,j+12,j+15]
        M=ms[tuple(int(bool(k&(1<<v))) for v in bits)]
        chain.append({(y,x):z.conjugate() for (x,y),z in M.items()} if adj else M)
    cur=chain[0]
    for T in chain[1:]:
        nxt={}
        for (a,b),z in cur.items():
            for (c,d),w in T.items():
                if b==c: nxt[a,d]=nxt.get((a,d),0)+z*w
        cur=nxt
    return sum(w for (a,b),w in cur.items() if a==b)
direct=[0j]*(1<<18)
for li in product(range(2),repeat=3):
    for ri in product(range(2),repeat=3):
        for aa in product(digs,repeat=6):
            eq=[[] for _ in range(18)]; z=1
            for n,(i,j,adj) in enumerate(cyc):
                ll=labels(li[i],ri[j],aa[n]); where=[i,i+3,i+6,j+9,j+12,j+15]
                for v,w in zip(where,ll): eq[v].append(w)
                y=atoms[li[i],ri[j],aa[n]]
                z*=y.conjugate() if adj else y
            k=sum(1<<i for i,(a,b) in enumerate(eq) if a==b)
            direct[k]+=z
for i in range(18):
    for m in range(1<<18):
        if not(m&(1<<i)): direct[m]+=direct[m|1<<i]
masks={0,(1<<18)-1,*[1<<i for i in range(18)],
       *[(1<<i)|(1<<j) for i in range(18) for j in range(i+1,18)],
       *[rng.randrange(1<<18) for _ in range(1000)]}
for k in masks:
    assert trace(k)==direct[k]

corners=list(product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))))
h=lambda n,s,q:n+s+q-1
f=lambda n,s,q:n+s-q
cases=(lambda n,s,q:3*f(n,s,q)+7*h(n,s,q)-4*n,lambda n,s,q:n-2*h(n,s,q),
       lambda n,s,q:2*f(n,s,q)-2*h(n,s,q),lambda n,s,q:f(n,s,q)+5*h(n,s,q)+s-4*n,
       lambda n,s,q:f(n,s,q)+h(n,s,q)-n)
assert [max(case(*x) for x in corners) for case in cases]==list(map(F,('-.007850','-.014530','-.249600','-.068605','-.109580')))
print(right_phase,left_phase,'right/left-u reciprocity tests;',right_lock,left_lock,'quadratic locks;',len(masks),'joint exact selector tests; corners pass.')
