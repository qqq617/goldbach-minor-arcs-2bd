"""Exact one-sided complex square and overlap partition tests."""
from fractions import Fraction as F
from itertools import product

vals=list(product(range(-2,3),repeat=2))
tested=0
for V in product(vals,repeat=3):
    sq=lambda a:a[0]**2+a[1]**2
    diag=sum(sq(v) for v in V)
    whole=sq(tuple(sum(v[i] for v in V) for i in (0,1)))
    pair=sum(a[0]*b[0]+a[1]*b[1] for i,a in enumerate(V) for j,b in enumerate(V) if i!=j)
    imag=sum(a[1]*b[0]-a[0]*b[1] for i,a in enumerate(V) for j,b in enumerate(V) if i!=j)
    assert imag==0 and -pair==diag-whole and -pair<=diag
    tested+=1

tuples=list(product((0,1),repeat=5)) # (common role p, its angle, other three roles)
part=0
for a,b in product(tuples,repeat=2):
    if a[0]!=b[0] or a[1]==b[1]:
        continue
    overlap=[i for i in (2,3,4) if a[i]==b[i]]
    exact=not overlap
    partition=sum(1 for i in (2,3,4) if i in overlap and all(j>=i for j in overlap))
    assert int(exact)+partition==1
    part+=1
assert (F('.0085')-F('.1340'))/2+F('.1500925')/4==F('-.025226875')
print('exact complex square and overlap partition counts:',tested,part)
