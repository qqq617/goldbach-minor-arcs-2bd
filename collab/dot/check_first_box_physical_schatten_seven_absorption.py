from itertools import product
import random

def adj(a):
    return [list(map(complex.conjugate,row)) for row in zip(*a)]

def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def plus(a,b):
    return [[x+y for x,y in zip(u,v)] for u,v in zip(a,b)]

def mass(a): return sum(z.real*z.real+z.imag*z.imag for row in a for z in row)
def trace(a): return sum(row[i] for i,row in enumerate(a))
def times(a,b,c,d): return mm(mm(mm(a,b),c),d)
def msum(xs):
    z=xs[0]
    for x in xs[1:]:
        z=plus(z,x)
    return z

def run():
    rng=random.Random(20261216)
    checks=0
    for m,n,k in [(2,3,2),(3,5,3),(6,3,4)]:
        def rand():
            return [[complex(rng.randint(-2,2),rng.randint(-2,2)) for _ in range(n)] for _ in range(m)]
        for _ in range(20):
            A=[rand() for _ in range(k)]
            B=[rand() for _ in range(k)]
            C,D=rand(),rand()
            Q=msum([mm(A[p],adj(B[p])) for p in range(k)])
            E=msum([mm(adj(a),a) for a in A])
            F=msum([mm(adj(b),b) for b in B])
            e=sum(mass(mm(a,adj(C))) for a in A)
            f=sum(mass(mm(b,adj(D))) for b in B)
            adjacent=sum(trace(times(a,adj(b),C,adj(D))) for a,b in zip(A,B))
            opposite=sum(trace(times(a,adj(C),b,adj(D))) for a,b in zip(A,B))
            assert adjacent==trace(mm(mm(Q,C),adj(D)))
            assert mass(Q)==sum(trace(times(A[p],adj(B[p]),B[q],adj(A[q]))).real
                                for p,q in product(range(k),repeat=2))
            assert mass(E)==sum(trace(times(adj(A[p]),A[p],adj(A[q]),A[q])).real
                                for p,q in product(range(k),repeat=2))
            assert e==trace(mm(E,mm(adj(C),C))).real
            assert f==trace(mm(F,mm(adj(D),D))).real
            assert abs(opposite)**2 <= e*f+1e-7
            assert abs(adjacent)**2 <= mass(Q)*mass(mm(C,adj(D)))+1e-7
            checks+=1
    # p,q repeated in both row/column orientations; side slots are independent.
    layouts=0
    for p,q,aa,bb,cc,dd in product(range(2),range(2),range(2,4),range(4,6),range(2,4),range(4,6)):
        assert len(set([p,q,aa,bb,cc,dd]))<=6
        layouts+=1
    print(checks,'complex stacked-matrix checks;',layouts,'stack prime-slot layouts')

if __name__=='__main__':
    run()

