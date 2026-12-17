#!/usr/bin/env python3
"""Check exact signed inverse energies in sample composite periods."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import gcd,lcm,prod

pairs=energies=0
for p,gs,ms in ((77,(-2,-1,1,2),(1,2,3)),
                (91,(-2,-1,1,2),(1,2,3)),
                (251**2,(-3,-2,-1,1,2,3),(1,2,3)),
                (1021**2,(-2,-1,1,2),(5,))):
    for m in ms:
        # 2m products have a numerator bounded by 2m max|g|^(2m-1).
        if 2*m*max(map(abs,gs))**(2*m-1)>=p:
            continue
        rows=[(a,sum((Q(1,g) for g in a),Q()),
                 sum(pow(g,-1,p) for g in a)%p)
              for a in product(gs,repeat=m)]
        by_num=Counter(x for a,x,y in rows)
        by_mod=Counter(y for a,x,y in rows)
        assert sum(n*n for n in by_num.values())==sum(n*n for n in by_mod.values())
        for (a,x,y),(b,xp,yp) in product(rows,repeat=2):
            assert (x==xp)==(y==yp)
            if x==xp:
                L=lcm(*(abs(g) for g in a+b))
                assert prod(abs(g) for g in a+b)%(L*L)==0
                energies+=1
            pairs+=1
corners=list(product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),map(Q,(".5624",".5625"))))
assert max(9*(z+s-q)-s for z,s,q in corners)<0
assert max(z/2+s+q-1-Q(".008") for z,s,q in corners)==-Q(".000290")
print(pairs,"signed inverse congruences;",energies,"exact denominator-square cases")