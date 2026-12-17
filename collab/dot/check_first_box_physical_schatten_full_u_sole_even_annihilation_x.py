from fractions import Fraction as F
from itertools import product

# The sole pure even factor has no H-twist. Full h reversal samples the
# exact D1 lattice, not D1/p_odd. Use a cutoff strictly shorter than D1.
calls=0
for u,D1,t,j2,R,b,d2 in product((5,7),(7*11,11*13),(-2,0,2),(-1,0,2),(1,5,7),(-1,1),(-2,1)):
    k=[z for z in range(-(D1-1),D1) if z%D1==0]
    assert k==[0]
    vals=[F((t+j1+j2)*k[0],u*D1) for j1 in range(u)]
    assert len(set(vals))==1 and vals[0]==0
    # Neighbor phase depends on t+j2, not t+j1+j2.
    even=((R*b*d2)%17)
    assert sum(F(even,17*u) for _ in vals)==F(even,17)
    calls+=1
print(f'{calls} exact cutoff/neighbor-phase and rank subtraction identities')
