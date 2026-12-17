#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt
from random import Random
rng=Random(429061)
def prime(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))

# Non-vacuous true six-rational-survive and individual r pole zero.
u,r=59,347
ds=[53,47,29]; gs=[3,4,6]; ls=[2,3,5]
ps=[101,107,113]; aa=[19,-13,16]; bb=[27,-13,-3]
xi=sum((F(gs[i],ds[i])*(F(aa[i],ps[i])-F(bb[i],ps[(i+1)%3])) for i in range(3)),F(0))
assert all(xi.denominator%d==0 for d in ds+ps)
delta=aa[0]*ps[1]-bb[0]*ps[0]
assert delta==-2*r and prime(r)
for i in range(3): assert (u-ds[i])==gs[i]*ls[i]

# Exact modular-r cutoff phase and rank-one unique-digit identities.
phase=0; rankone=0
for p,q,r in product([31,37,41],[43,47],[53,59,61]):
    for H in [2,4,7,11,17]:
        pairs=[(a,b) for a,b in product(range(-H,H+1),repeat=2)
               if (a or b) and (a*q-b*p)%r==0]
        if not pairs: continue
        u,d,g,l=29,23,2,3
        a0,b0=pairs[0]
        hor=gcd(abs(a0),abs(b0)); a0//=hor;b0//=hor
        if not any(a0*b-b0*a for a,b in pairs):
            assert (a0*q-b0*p)%r==0
            k0=(a0*q-b0*p)//r
            assert k0
            for a,b in pairs:
                if not(a and b): continue
                j=a//a0
                assert (a,b)==(j*a0,j*b0)
                assert (a*q-b*p)//r==j*k0
                rankone+=1
        seen=set()
        for a,b in pairs:
            if not(a and b): continue
            k=(a*q-b*p)//r
            assert k and k not in seen
            seen.add(k)
            c=u*r
            orig=F((2*g*(a*q-b*p)*pow(d*p*q,-1,c))%c,c)
            final=F((-2*k*pow(l*p*q,-1,u))%u,u)
            assert (orig-final).denominator==1
            phase+=1
assert phase and rankone

# All combinations of row d/r and column p label types are literal refinements.
rows=((5,2),(7,3)); ps=(13,17); r=19; ds=(-2,-1,1,2)
atoms={(i,j,a):rng.choice((-1,1,1j,-1j))
       for i,j,a in product(range(2),range(2),ds)}
cyc=((0,0,0),(1,0,1),(1,1,0),(2,1,1),(2,2,0),(0,2,1))
def lab(i,j,a):
    d,g=rows[i];p=ps[j]
    return a*pow(p,-1,d)%d,a*pow(p,-1,r)%r,a*g*pow(d,-1,p)%p
def table(ld,lr,rp):
    out={}
    for i,j,a in atoms:
        s,v,t=lab(i,j,a)
        key=((i,s if ld else None,v if lr else None),(j,t if rp else None))
        out[key]=out.get(key,0)+atoms[i,j,a]
    return out
mat={(a,b,c):table(a,b,c) for a,b,c in product(range(2),repeat=3)}
def trace_sparse(mask):
    mats=[]
    for i,j,adj in cyc:
        key=tuple(int(bool(mask&(1<<b))) for b in [i,3+i,6+j])
        m=mat[key]
        mats.append({(y,x):z.conjugate() for (x,y),z in m.items()} if adj else m)
    v=mats[0]
    for w in mats[1:]:
        nxt={}
        for (a,b),z in v.items():
            for (c,d),x in w.items():
                if b==c: nxt[a,d]=nxt.get((a,d),0)+z*x
        v=nxt
    return sum(z for (a,b),z in v.items() if a==b)

direct=[0j]*512
for arows in product(range(2),repeat=3):
    for acols in product(range(2),repeat=3):
        for digs in product(ds,repeat=6):
            lists=[[] for _ in range(9)]; z=1
            for h,(i,j,adj) in enumerate(cyc):
                s,v,t=lab(arows[i],acols[j],digs[h])
                lists[i].append(s);lists[3+i].append(v);lists[6+j].append(t)
                y=atoms[arows[i],acols[j],digs[h]]
                z*=y.conjugate() if adj else y
            mask=sum(1<<i for i,(a,b) in enumerate(lists) if a==b)
            direct[mask]+=z
for k in range(512):
    assert trace_sparse(k)==sum(v for j,v in enumerate(direct) if j&k==k)

corners=list(product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))))
h=lambda n,s,q:n+s+q-1
f=lambda n,s,q:n+s-q
assert max(s/2-h(n,s,q) for n,s,q in corners)==F('-.002295')
assert max(f(n,s,q)+5*h(n,s,q)-3*s for n,s,q in corners)==F('-.109145')
assert max(3*h(n,s,q)-2*s for n,s,q in corners)==F('-.142165')
assert max(2*f(n,s,q)+5*h(n,s,q)-2*n-2*s for n,s,q in corners)==F('-.361325')
print(phase,'r-gated phase tests;',rankone,'rank-one identities; 512 exact 3-refinement selector traces; corners pass.')
