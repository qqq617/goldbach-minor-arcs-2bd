# a-side component shapes: smooth/SW factors (exponents, sum=1) after Heath-Brown; tiny factors ignored.
# Tools uniform in a~x using only Weil-type inputs:
#  T1 Fouvry87 Cor2(i): a subproduct beta with nu in [eps, min(1/10, 1-9l/5)) (needs well-factorable modulus)
#  T2 Selberg-Hooley (Lichtman Prop 3.2): two smooth factors, rest M with l <= 2/3 - M
#  T3 Type I: one smooth factor >= l
import itertools
EPS=0.01
def subsums(f):
    s=set()
    for r in range(1,len(f)+1):
        for c in itertools.combinations(f,r): s.add(round(sum(c),6))
    return s
def covered(f,l):
    numax=min(0.1,1-9*l/5)
    if any(EPS<=x<numax for x in subsums(f)): return 'T1'
    if max(f)>=l: return 'T3'
    g=sorted(f,reverse=True)
    if len(g)>=2 and l<=2/3-(1-g[0]-g[1]): return 'T2'
    return None
grid=[i/20 for i in range(1,20)]
for l in (0.505,0.52,0.54,0.555):
    bad=[]
    for k in (2,3,4):
        for f in itertools.combinations_with_replacement(grid,k):
            if abs(sum(f)-1)>1e-9: continue
            if covered(list(f),l) is None: bad.append(f)
    print(f'level {l}: uncovered shapes {len(bad)}; e.g.',bad[:6])

print('--- adding T5: Zhang-style (Maynard Prop 8.2, Weil only), subproduct in ((12l-4)/5, 1-(12l-4)/5), modulus flexible')
def covered5(f,l):
    c=covered(f,l)
    if c: return c
    w=(12*l-4)/5
    if any(w<x<1-w for x in subsums(f)): return 'T5'
    return None
grid=[i/20 for i in range(1,20)]
for l in (0.505,0.52,0.54,0.555):
    bad=[]
    for k in (2,3,4,5,6):
        for f in itertools.combinations_with_replacement(grid,k):
            if abs(sum(f)-1)>1e-9: continue
            if covered5(list(f),l) is None: bad.append(f)
    print(f'level {l}: uncovered {len(bad)}; e.g.',bad[:8])
