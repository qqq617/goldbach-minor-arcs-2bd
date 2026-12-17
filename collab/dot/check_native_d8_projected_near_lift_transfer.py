#!/usr/bin/env python3
"""Near-lift full-grid transfer finite graphs and rational corners."""
from itertools import combinations,product
from fractions import Fraction as Q
edges=[(i,j) for i,j in combinations(range(8),2) if i//2!=j//2]
# All set partitions of 8 realize all attainable connected slot components.
def partitions(n):
    if n==0:
        yield ()
        return
    for parts in partitions(n-1):
        yield parts+((n-1,),)
        for i,a in enumerate(parts):
            yield parts[:i]+(a+(n-1,),)+parts[i+1:]
def comps(vertices,pairs):
    conn={i:{i} for i in vertices}
    for i,j in pairs:
        t=conn[i]|conn[j]
        for k in t: conn[k]=t
    return list({tuple(sorted(t)) for t in conn.values()})
counts={}
for P in partitions(8):
    if not any(len(g)>1 for g in P):continue
    se=[(i,j) for g in P for i,j in combinations(g,2) if i//2!=j//2]
    if tuple(sorted(comps(range(8),se)))!=tuple(sorted(P)):continue
    cs=comps(range(4),[(i//2,j//2) for i,j in se])
    assert all(1<=len(c)<=4 for c in cs)
    marked={i for g in P if len(g)>1 for i in g}
    assert sum(len(g)==2 for g in P)<=4
    z=tuple(sorted((len(c),sum(i//2 in c for i in marked)) for c in cs))
    if len(cs)==1: assert 4<=len(marked)<=8
    if any(len(c)==3 for c in cs): assert 3<=len(marked)<=6
    counts[z]=counts.get(z,0)+1
for z,s,q in product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),map(Q,(".5624",".5625"))):
    h=z+s+q-1; v=s-h
    assert s-z+4*Q(".0014")<=Q(".015835")
    for size in range(3,9):
        assert (1-Q(size,2))*v+(size-1)*Q(".0014")<0
    assert s-z-h<0
assert sum(counts.values())>1000
print(sum(counts.values()),"connected slot partitions; types:",len(counts),"; exact corners passed")
