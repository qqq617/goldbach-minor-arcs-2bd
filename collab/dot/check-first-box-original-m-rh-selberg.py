from fractions import Fraction as Q
from itertools import product
frame=[(".14995",".15005"),(".25995",".26005"),(".49995",".5"),(".06245",".0625")]
for K,Z,expected in [(".185500",".289950",("-.000350","-.187100",".158100")),
                     (".190500",".299950",("-.000350","-.182100",".163100"))]:
    K,Z=Q(K),Q(Z); rows=[]
    for x,y,P,e in product(*(tuple(map(Q,r)) for r in frame)):
        q=P+e; h=K+q+x+y-1
        assert h<y
        rows.append((4*K+3*q+x-2-2*Z,5*K+2*q+2*x+4*y-3-2*Z,h))
    assert tuple(max(a[j] for a in rows) for j in range(3))==tuple(map(Q,expected))
print("32 exact RH corners")
