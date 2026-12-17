#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from random import Random
rng=Random(8167)
checks=0
# Exact edge orientation and the separate column expansion, every row intersection.
rows=[(i//2,(i*2+i//3)%4) for i in range(6)]
K=[[rng.randrange(-2,3)+1j*rng.randrange(-2,3) for p in range(4)]for x in rows]
B=[[sum(K[x][p]*K[y][p].conjugate() for p in range(4)) for y in range(6)]for x in range(6)]
for bits in range(1,64):
    def edge(x,y,e):
        return all(not(bits&(1<<(2*e+j))) or rows[x][j]==rows[y][j] for j in range(2))
    trace=0j; dist=0j; repeated=0j
    for x,y,z in product(range(6),repeat=3):
        if not(edge(x,y,0) and edge(y,z,1) and edge(z,x,2)): continue
        trace+=B[x][y]*B[y][z]*B[z][x]
        for p,q,s in product(range(4),repeat=3):
            val=K[x][p]*K[y][p].conjugate()*K[y][q]*K[z][q].conjugate()*K[z][s]*K[x][s].conjugate()
            if len({p,q,s})==3: dist+=val
            else: repeated+=val
            checks+=1
    assert trace==dist+repeated
corners=list(product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))))
w1=max(2*(z+s-q)+3*(z+s+q-1)-2*z for z,s,q in corners)
w2=max(2*(z+s-q)+3*(z+s+q-1)-z-s for z,s,q in corners)
assert (w1,w2)==(F('-.066425'),F('-.076560'))
print(checks,'exact masked cycle monomials;',float(w1),float(w2))
