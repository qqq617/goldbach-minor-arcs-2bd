#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from random import Random
rng=Random(203931)
ps=[29,31,37,41]
digits=[-3,-2,-1,1,2,3]
rows=[(7,1,3),(11,2,3),(13,3,2),(7,2,2),(17,2,1)]
# Abstract atomic complex coefficients, preserving the actual residue split.
k={(x,p,a):rng.randint(-2,2)+1j*rng.randint(-2,2)
   for x,p,a in product(range(len(rows)),ps,digits)}
Bp={}; Lp={}; B={}; L={}
for x,y,p in product(range(len(rows)),range(len(rows)),ps):
    dx,gx,_=rows[x]; dy,gy,_=rows[y]
    left={a*gx*pow(dx,-1,p)%p:k[x,p,a] for a in digits}
    right={b*gy*pow(dy,-1,p)%p:k[y,p,b] for b in digits}
    assert len(left)==len(right)==len(digits)
    Bp[x,y,p]=sum(k[x,p,a]*k[y,p,b].conjugate() for a,b in product(digits,repeat=2))
    Lp[x,y,p]=sum(k[x,p,a]*k[y,p,b].conjugate()
                  for a,b in product(digits,repeat=2) if (gx*dy*a-gy*dx*b)%p==0)
    assert Lp[x,y,p]==sum(v*right.get(t,0).conjugate() for t,v in left.items())
for x,y in product(range(len(rows)),repeat=2):
    B[x,y]=sum(Bp[x,y,p] for p in ps); L[x,y]=sum(Lp[x,y,p] for p in ps)

# All seven edge subsets and all 64 row equality masks; verify regrouping first
# by exact row distinctness and then by genuine right-prime repetitions.
checks=0
for gate in range(1,8):
    edge_m=[L if gate&(1<<i) else B for i in range(3)]
    prime_m=[Lp if gate&(1<<i) else Bp for i in range(3)]
    row_ie=0j
    tab=[]
    for xyz in product(range(len(rows)),repeat=3):
        edges=[(xyz[i],xyz[(i+1)%3]) for i in range(3)]
        eq=sum((1<<(2*i+j)) for i,(x,y) in enumerate(edges) for j,kj in enumerate([0,2])
               if rows[x][kj]==rows[y][kj])
        v=edge_m[0][edges[0]]*edge_m[1][edges[1]]*edge_m[2][edges[2]]
        tab.append((eq,v,edges))
    for mask in range(64):
        row_ie+=(-1)**mask.bit_count()*sum(v for eq,v,ed in tab if eq&mask==mask)
    assert row_ie==sum(v for eq,v,ed in tab if eq==0)
    allsum=dist=rep2=rep3=0j
    for eq,v,ed in tab:
        if eq: continue
        for pp in product(ps,repeat=3):
            vals=[prime_m[i][(*ed[i],pp[i])] for i in range(3)]
            term=vals[0]*vals[1]*vals[2]
            allsum+=term
            if len(set(pp))==3: dist+=term
            elif len(set(pp))==2: rep2+=term
            else: rep3+=term
            checks+=1
    assert row_ie==allsum==dist+rep2+rep3
assert checks

corners=list(product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))))
h=lambda n,s,q:n+s+q-1
f=lambda n,s,q:n+s-q
ep=[]
for n,s,q in corners:
    H=h(n,s,q); G=f(n,s,q)
    ep.append((3*G+2*H-2*s, 2*G+2*H-2*s, 3*H-2*s, 3*G+3*H-2*s,
               2*G+3*H-n-s, 2*G+5*H-2*n-s, 2*G+3*H-2*n))
expected=tuple(map(F,('-.211595','-.239430','-.142165','-.058960','-.076560','-.061140','-.066425')))
assert tuple(map(max,zip(*ep)))==expected
print(checks,'exact mixed trace terms under 7 selectors and full row IE; lattice counts in predecessor; exact corners pass.')
