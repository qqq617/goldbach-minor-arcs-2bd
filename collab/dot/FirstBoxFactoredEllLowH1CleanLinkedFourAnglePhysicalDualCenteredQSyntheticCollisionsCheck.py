from fractions import Fraction as F
from itertools import product
from math import gcd, prod

def E(p, r, f, xi, z):
    return p * ((r + f * xi * z) % p == 0) - 1

def w(i, z):
    return (i + 3) * (z + 2) - (z*z if i % 2 else z**3)

partitions = (((0,), (1,), (2,)), ((0, 1), (2,)), ((0, 2), (1,)), ((0,), (1, 2)), ((0, 1, 2),))
coeff = (1, -1, -1, -1, 2)
A = range(-2, 3)
checks = dict(partition=0, disjoint=0, lifts=0, projectors=0, deleted_frequency=0)
for primes, f in [((3,5,7,11),13), ((5,7,11,13),6), ((3,7,11,13),10)]:
    Q = prod(primes)
    for r,xi in product(range(-7,8),[-17,-1,1,17]):
        if gcd(xi,Q) != 1:
            continue
        count = 0
        for i in range(1,4):
            groups = [(0,i)] + [(j,) for j in range(1,4) if j != i]
            R = 0
            for z in product(A, repeat=3):
                if len(set(z)) < 3:
                    continue
                R += prod(w(j,z[k])*E(primes[j],r,f,xi,z[k])
                          for k,G in enumerate(groups) for j in G)
            C = 0
            for pp,c in zip(partitions,coeff):
                for vals in product(A, repeat=len(pp)):
                    allz = {z:vals[k] for k,B in enumerate(pp) for z in B}
                    C += c*prod(w(j,allz[k])*E(primes[j],r,f,xi,allz[k])
                                for k,G in enumerate(groups) for j in G)
            assert R == C
            count += R
            checks["partition"] += 1
        both = 0
        for z in product(A, repeat=4):
            if len(set(z[1:])) != 3 or z[0] not in z[1:]:
                continue
            assert sum(z[0] == z[i] for i in range(1,4)) == 1
            both += prod(w(j,z[j])*E(primes[j],r,f,xi,z[j]) for j in range(4))
        assert both == count
        checks["disjoint"] += 1
    for blocks in [((0,1),(2,),(3,)),((0,1),(2,3)),((0,1,2),(3,)),((0,1,2,3),)]:
        M = [prod(primes[i] for i in block) for block in blocks]
        for al in product(range(1,3),repeat=4):
            L = [sum(m//primes[i]*al[i] for i in I) % m for I,m in zip(blocks,M)]
            assert all(gcd(l,m)==1 for l,m in zip(L,M))
            Lam = sum((Q//m)*l for m,l in zip(M,L))
            for ar in [a for a in range(1,f+1) if f%a==0]:
                for u_lift in range(-2,3):
                    u = ar*Lam-Q*u_lift
                    V = f//ar*u
                    assert gcd(V,Q)==1
                    for xi in [-17,-1,1,17]:
                        if gcd(xi,Q) != 1:
                            continue
                        j=[(f*xi*l)%m for m,l in zip(M,L)]
                        R=sum((Q//m)*x for m,x in zip(M,j))
                        assert (R-V*xi)%Q == 0
                        # Lift one angle by its block period to enforce the integer relation.
                        j[0] += M[0]*((V*xi-R)//Q)
                        assert sum((Q//m)*x for m,x in zip(M,j)) == V*xi
                        for jI,m in zip(j,M):
                            assert (jI*pow(f*xi,-1,m)-L[M.index(m)])%m==0
                        checks["lifts"] += 1
                        # Original signed left inverse projector.
                        for t in [v for v in (1,17,19) if gcd(v,Q)==1]:
                            d=f*t
                            C=d*abs(V)
                            Rmod=sum(x*pow(m,-1,C) for m,x in zip(M,j))%C
                            for nu in (-2,-1,1,2):
                                assert (nu*(1 if V>0 else -1)*Rmod
                                        - abs(V)*nu*xi*pow(Q,-1,d))%C == 0
                                checks["projectors"] += 1
                            for m in M:
                                for e in [x for x in range(1,m+1) if m%x==0]:
                                    assert (e*pow(m,-1,C)-pow(m//e,-1,C))%C==0
                                    checks["deleted_frequency"] += 1
margin=(F(85,10000)-F(1340,10000))/2
assert margin==F(-251,4000) and margin<F(-54,10000)
print(checks,margin)
