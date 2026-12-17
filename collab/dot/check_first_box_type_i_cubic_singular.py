#!/usr/bin/env python3
"""Exact all-distinct cubic, boundary, singular-root classification."""
from fractions import Fraction
from itertools import permutations,product
from random import Random

def projective(p):
    return [(1,b,c) for b,c in product(range(p),repeat=2)]+[(0,1,c) for c in range(p)]+[(0,0,1)]
def four(p,coords):
    a,b,w=coords
    return a,b,(-a-b-w)%p,w
def val(p,m,v):
    return sum(m[j]*prod_except(v,j) for j in range(4))%p
def prod_except(v,j):
    out=1
    for k,x in enumerate(v):
        if k!=j: out*=x
    return out
def singular(p,m,v):
    g=[sum(m[j]*prod_except(v_pair(v,k),j) for j in range(4) if j!=k)%p
       for k in range(4)]
    return len(set(g))==1
def v_pair(v,i):
    return tuple(1 if j==i else x for j,x in enumerate(v))
def roots(p,m):
    eta=next(x for x in range(1,p) if pow(x,(p-1)//2,p)!=1)
    sets=[]
    for a in m:
        rt=[(v,0) for v in range(1,p) if v*v%p==a]
        if not rt: rt=[(0,v) for v in range(1,p) if eta*v*v%p==a]
        assert len(rt)==2
        sets.append(rt)
    ans=[]
    for ws in product(*sets):
        if all(sum(v[k] for v in ws)%p==0 for k in (0,1)): ans.append(ws)
    return ans

def run():
    rng=Random(12)
    curves=bad=torus=boundary=0
    for p in (5,7,11,13,17,19):
        units=tuple(range(1,p))
        inv={a:pow(a,-1,p) for a in units}
        points=[four(p,v) for v in projective(p)]
        tests=list(permutations(units,4)) if p<=7 else [
            tuple(rng.sample(units,4)) for _ in range(100)]
        for m in tests:
            C=[v for v in points if val(p,m,v)==0]
            partial=[v for v in C if 0 in v]
            assert len(partial)==6 and all(v.count(0)==2 for v in partial)
            assert not any(singular(p,m,v) for v in partial)
            N=N0=0
            for t,b in product(units,repeat=2):
                u= (-(m[3]+m[0]*inv[t]+m[1]*inv[b]))%p
                if u==0: continue
                v=m[2]*inv[u]%p
                N+=1
                N0+=int((t+b+v+1)%p==0)
            assert N==p*p-3*p+3 and N0==len(C)-6
            # Projective scaling of full exponential sum: each nonzero base
            # phase contributes -1, each zero phase p-1.
            cnt=Fraction(N0*(p-1)-(N-N0),p*p)-Fraction(1,p**3)
            assert cnt==Fraction(len(C)-p-3,p)-Fraction(3,p*p)-Fraction(1,p**3)
            singular_points=[v for v in C if singular(p,m,v)]
            rr=roots(p,m)
            assert len(singular_points)==int(bool(rr))
            if rr:
                assert all(all(y==0 for x,y in ws) or all(x==0 for x,y in ws) for ws in rr)
                assert p<=len(C)<=p+2
                bad+=1
            curves+=1;torus+=N;boundary+=len(partial)
    return curves,bad,torus,boundary
if __name__=="__main__":
    print("Cubic cases, singular cases, torus incidences, boundary points:",run())
