"""Finite checks of unchanged full-u projected stacks and colored role types."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

def parts(a=(0,)):
    if len(a)==8:
        if all(a[i]!=a[i+1] for i in range(0,8,2)):
            yield a
        return
    for t in range(max(a)+2):
        yield from parts(a+(t,))

patterns={}
for a in parts():
    k=len(set(a))
    patterns.setdefault(k,set()).add(tuple(sorted((a.count(x) for x in set(a)),reverse=True)))
assert patterns[5]=={(4,1,1,1,1),(3,2,1,1,1),(2,2,2,1,1)}
assert patterns[6]=={(3,1,1,1,1,1),(2,2,1,1,1,1)}
assert patterns[7]=={(2,1,1,1,1,1,1)}
assert patterns[8]=={(1,1,1,1,1,1,1,1)}
assert set(patterns)==set(range(2,9))

checks=0
for u,R,p,q in [(17,35,23,29),(13,49,23,31),(19,25,29,31)]:
    c=u*R
    for sg in (-1,1):
        xi={(a*pow(p,-1,c)+sg*b*pow(q,-1,c))%c
            for a,b in product(range(-3,4),repeat=2)}
        assert len(xi)==49
        assert len({p*q*n%c for n in range(-7,8)})==15
        checks+=1

def adj(A):
    return [list(map(complex.conjugate,row)) for row in zip(*A)]
def mm(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def add(xs):
    return [[sum(X[i][j] for X in xs) for j in range(len(xs[0][0]))]
            for i in range(len(xs[0]))]
def tr(A):
    return sum(row[i] for i,row in enumerate(A))
def sq(A):
    return tr(mm(A,adj(A))).real

rng=Random(762)
for u,R in ((3,8),(5,9),(7,12)):
    # Integral scalar version u*Pi_u: scaled all equally.
    def projected():
        A=[[complex(rng.randrange(-2,3),rng.randrange(-2,3)) for j in range(R)]
           for i in range(u)]
        A[0][0]=0  # actual physical origin removed before contraction
        return [[u*A[i][j]-sum(A[s][j] for s in range(u)) for j in range(R)]
                for i in range(u)]
    for _ in range(12):
        A=[projected() for _ in range(3)]
        B=[projected() for _ in range(3)]
        D,E=projected(),projected()
        Q=add([mm(a,adj(b)) for a,b in zip(A,B)])
        La=add([mm(adj(a),a) for a in A])
        Lb=add([mm(adj(b),b) for b in B])
        assert sq(Q)==sum(tr(mm(mm(mm(a,adj(b)),d),adj(c))).real
                          for (a,b),(c,d) in product(zip(A,B),repeat=2))
        adjacent=sum(tr(mm(mm(mm(a,adj(b)),D),adj(E))) for a,b in zip(A,B))
        opposite=sum(tr(mm(mm(mm(a,adj(D)),b),adj(E))) for a,b in zip(A,B))
        assert adjacent==tr(mm(mm(Q,D),adj(E)))
        x=sum(sq(mm(a,adj(D))) for a in A)
        y=sum(sq(mm(b,adj(E))) for b in B)
        assert x==tr(mm(La,mm(adj(D),D))).real
        assert y==tr(mm(Lb,mm(adj(E),E))).real
        assert opposite.real**2+opposite.imag**2<=x*y
        checks+=1

noise=0
for dbl in [None]+list(combinations(range(8),2)):
    a=list(range(8))
    if dbl: a[dbl[1]]=a[dbl[0]]
    if any(a[i]==a[i+1] for i in range(0,8,2)):
        continue
    for mark in product(((1,0),(0,1),(1,1)),repeat=4):
        slots=sum(mark,())
        assert any(m and a.count(x)==1 for m,x in zip(slots,a))
        noise+=1

endpoints=[]
for z,s,q in product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))):
    h=z+s+q-1
    endpoints.append((2*h-s,2*h-z))
assert tuple(map(max,zip(*endpoints)))==(F(".005285"),F(".015420"))
print("Exact multiplicity partitions;",checks,"CRT / projected-stack identities;",
      noise,"centered-selector configs and exact corner budgets pass")
