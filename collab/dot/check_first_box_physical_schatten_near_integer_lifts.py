#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import combinations,product

# Exhaust every allowed graph on 8 slots using partitions -> connected
# components; inadmissible within-corner-only nontrivial blocks are skipped.
def partitions(xs):
    if not xs:
        yield []
        return
    x=xs[0]
    for pp in partitions(xs[1:]):
        yield [[x]]+pp
        for j in range(len(pp)):yield pp[:j]+[[x]+pp[j]]+pp[j+1:]
cnt=0
types=set()
for p in partitions(list(range(8))):
    if any(len(bl)>1 and len({a//2 for a in bl})==1 for bl in p):continue
    adjacency=[{i} for i in range(4)]
    marked=set()
    t=0
    for bl in p:
        if len(bl)==1:continue
        marked.update(bl)
        if len(bl)==2:t+=1
        co={a//2 for a in bl}
        for i in co:adjacency[i].update(co)
    unseen=set(range(4))
    while unseen:
        stack=[min(unseen)];comp=set()
        while stack:
            j=stack.pop()
            if j in comp:continue
            comp.add(j);stack+=list(adjacency[j])
        unseen-=comp
        k=len(comp);r=sum(a//2 in comp for a in marked)
        if k>=2:
            assert k<=r<=2*k
            types.add((k,r,2*k-r))
        else: assert r==0
    assert t<=4
    cnt+=1
assert {(3,3,3),(3,4,2),(4,4,4),(4,5,3),(2,3,1)}<=types
print("raw near-lift partitions and corner counts:",cnt,sorted(types))

L=F(".0035");V=F(".1473")
assert max(V*(1-F(s,2))+L*(s-1) for s in range(3,9)) <0
assert 4*L==F(".014") and F(".016")-4*L==F(".002")
assert 2*L+F(".01542")/2 < F(".016")
def with_windows(b):
    win=F(".01542")
    return (2*b,F(4,3)*(b+win/4),b+win/2)
sim=with_windows(2*L)
one=with_windows(F(".0075"))
assert max(sim)==F(".01471") and max(one)==F(".01521")
assert max(sim+one)<F(".016")
print("exact simultaneous and selected mixed-window bounds:",[float(t) for t in sim],[float(t) for t in one])
