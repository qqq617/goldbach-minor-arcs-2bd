"""Condition on a shared line, then compare primitive subsets and row norms."""
from check_567 import line,directions
from itertools import combinations,product
from math import gcd
from fractions import Fraction as F


def lattice(p,z,c,x):
    if z==p:
        return -x,c//p
    return c,(x-z*c)//p


def to_original(p,z,u,v):
    if z==p:
        return p*v,-u
    return u,z*u+p*v


def matrix(s,t):
    f=[[((i+1)**2*(k+2)+2*i*k*k+s+t)%17 for k in range(t+1)] for i in range(s+1)]
    rows=list(map(sum,f))
    cols=list(map(sum,zip(*f)))
    return [[(s+1)*(t+1)*f[i][k]-(s+1)*rows[i]-(t+1)*cols[k]+sum(rows)
             for k in range(t+1)] for i in range(s+1)]


def finite():
    primes=(3,5,7,11)
    mat={(s,t):matrix(s,t) for s,t in combinations(primes,2)}
    for f in mat.values():
        assert all(sum(r)==0 for r in f) and all(sum(r)==0 for r in zip(*f))
        assert any(f[i][k]*f[0][0]!=f[0][k]*f[i][0]
                   for i in range(1,len(f)) for k in range(1,len(f[0])))
    def a(s,t,i,k):
        return mat[s,t][i][k] if s<t else mat[t,s][k][i]
    n=0
    for s,t in product(primes,repeat=2):
        if s==t:
            continue
        tot=0
        for z in range(s+1):
            ids=[line(t,*to_original(s,z,1 if i<t else 0,i if i<t else 1))
                 for i in range(t+1)]
            assert sorted(ids)==list(range(t+1))
            assert sum(a(s,t,z,k) for k in ids)==0
            tot+=sum(F(a(s,t,z,k)**2,t+1) for k in ids)
            n+=1
        assert tot==sum(F(a(s,t,z,k)**2,t+1) for z in range(s+1)
                        for k in range(t+1))
    U=list(directions(2,-.375,.5,30))
    for c,x,r in U:
        ls={s:line(s,c,x) for s in primes}
        f={(s,t):b[ls[s]][ls[t]] for (s,t),b in mat.items()}
        C=sum(y*w for i,y in f.items() for j,w in f.items() if set(i)&set(j))
        rows=0
        for s,z in ls.items():
            u,v=lattice(s,z,c,x)
            assert gcd(u,v)==1 and to_original(s,z,u,v)==(c,x)
            rows+=sum(a(s,t,z,ls[t]) for t in primes if s!=t)**2
        assert rows-sum(y*y for y in f.values())==C
    e=0
    for (s,t),b in mat.items():
        w=[[0]*(t+1) for i in range(s+1)]
        for c,x,r in U:
            w[line(s,c,x)][line(t,c,x)]+=(c-2*x)%23-11
        proj=[[(s+1)*(t+1)*w[i][k]-(s+1)*sum(w[i])-(t+1)*sum(r[k] for r in w)
               +sum(map(sum,w)) for k in range(t+1)] for i in range(s+1)]
        Y=sum(b[i][k]*proj[i][k] for i in range(s+1) for k in range(t+1))
        assert Y==(s+1)*(t+1)*sum(b[line(s,c,x)][line(t,c,x)]*((c-2*x)%23-11)
                                  for c,x,r in U)
        e+=1
    print('line permutations, directions, projected dual pairings',n,len(U),e)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(568,'AProjectiveSieveOnProductSpaces')
