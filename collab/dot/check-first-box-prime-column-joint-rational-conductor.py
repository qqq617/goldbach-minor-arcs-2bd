#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from random import Random
rng=Random(402970)
digits=(-2,-1,1,2)
rows=((5,2,9),(7,2,8))
ps=(13,17)
atom={(i,j,a):rng.choice((-1,1,1j,-1j)) for i,j,a in product(range(2),range(2),digits)}
cyc=((0,0,0),(1,0,1),(1,1,0),(2,1,1),(2,2,0),(0,2,1))
# left positions 0..2, right 3..5; cyclic adjoints per orientation.
def residue(i,j,a):
    d,g,_=rows[i];p=ps[j]
    return a*pow(p,-1,d)%d,a*g*pow(d,-1,p)%p
def table(ls,rs):
    B={}
    for i,j,a in atom:
        s,t=residue(i,j,a)
        key=((i,s if ls else None),(j,t if rs else None))
        B[key]=B.get(key,0)+atom[i,j,a]
    return B
mat={(l,r):table(l,r) for l,r in product(range(2),repeat=2)}

def cycle_sparse(factors):
    P=factors[0]
    for Q in factors[1:]:
        nxt={}
        for (a,b),z in P.items():
            for (c,d),w in Q.items():
                if b==c: nxt[a,d]=nxt.get((a,d),0)+z*w
        P=nxt
    return sum(z for (a,b),z in P.items() if a==b)

def trace_for_mask(mask):
    factors=[]
    for i,j,adj in cyc:
        M=mat[int(bool(mask&(1<<i))),int(bool(mask&(1<<(3+j))))]
        factors.append({(b,a):z.conjugate() for (a,b),z in M.items()} if adj else M)
    return cycle_sparse(factors)

# Aggregate the same true digit tuples directly, then sum exact local subsets.
gates=[0j]*64
for xxx in product(range(2),repeat=3):
    for ppp in product(range(2),repeat=3):
        for dd in product(digits,repeat=6):
            val=1; edges=[[] for _ in range(6)]
            for e,(i,j,adj) in enumerate(cyc):
                s,t=residue(xxx[i],ppp[j],dd[e])
                edges[i].append(s);edges[3+j].append(t)
                z=atom[xxx[i],ppp[j],dd[e]]
                val*=z.conjugate() if adj else z
            eq=sum((1<<i) for i,(a,b) in enumerate(edges) if a==b)
            gates[eq]+=val
for i in range(64):
    assert trace_for_mask(i)==sum(z for M,z in enumerate(gates) if M&i==i)

# Exact role-color expectation for each of the three separate original label axes.
color_checked=0
for tup in product(range(4),repeat=3):
    valid=0
    for coloring in product(range(3),repeat=4):
        valid+=all(coloring[tup[i]]==i for i in range(3))
    assert F(valid,3**4)==(F(1,27) if len(set(tup))==3 else 0)
    color_checked+=1
assert F(1,27)**3==F(1,3**9)

# Rational left-cancel and CRT reciprocity on true units, including signed k and n.
crt_checked=0
for d,g,p,q,a,b in product([7,11,13],[1,2,3],[29,31],[37,41],range(-6,7),range(-6,7)):
    if not(a and b) or (a*q-b*p)%d: continue
    k=(a*q-b*p)//d
    assert k
    u,r=19,47;c=u*r;D=p*q;n=g*k
    raw=F((2*g*(a*q-b*p)*pow(d*D,-1,c))%c,c)
    reduced=F((2*n*pow(D,-1,c))%c,c)
    recip=F(-2*n*pow(c,-1,D),D)+F(2*n,c*D)
    assert raw==reduced and (raw-recip).denominator==1
    crt_checked+=1
assert crt_checked

corners=list(product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))))
h=lambda n,s,q:n+s+q-1
f=lambda n,s,q:n+s-q
assert max(6*h(n,s,q)-3*n+(f(n,s,q)+n-h(n,s,q)-s)/2 for n,s,q in corners)==F('-.0213075')
assert max(3*h(n,s,q)-2*s for n,s,q in corners)==F('-.142165')
assert max(2*f(n,s,q)+5*h(n,s,q)-4*n for n,s,q in corners)==F('-.341055')
assert max(f(n,s,q)+h(n,s,q)+s-n for n,s,q in corners)==F('.190605')
print('64 exact heterogeneous six-factor gates;',color_checked,'role-color probability checks;',crt_checked,'left reciprocity checks; rational corners pass.')
