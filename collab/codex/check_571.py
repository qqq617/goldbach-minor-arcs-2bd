"""The whole projective line at prime powers, with all nonprimitive frequencies."""
from collections import defaultdict,Counter
from itertools import product
from fractions import Fraction
from math import prod


def label(p,a,c,x):
    if a==0:
        return 0
    q=p**a
    if c%p:
        return x*pow(c,-1,q)%q
    if x%p:
        return q+(c*pow(x,-1,q)%q)//p
    return None


def line_vectors(p,a):
    if not a:
        return [(1,0)]
    return [(1,z) for z in range(p**a)]+[(p*z,1) for z in range(p**(a-1))]


def primitive_function(p,a,seed):
    V=line_vectors(p,a)
    rows=defaultdict(list)
    for i,(c,x) in enumerate(V):
        assert label(p,a,c,x)==i
        rows[label(p,a-1,c,x)].append(i)
    out=[(i**3+seed*i+7*i*i)%101 for i in range(len(V))]
    for r in rows.values():
        m=sum(out[j] for j in r)
        for j in r:
            out[j]=out[j]*len(r)-m
        assert not sum(out[j] for j in r)
    return out


def finite():
    n=z=w=0
    for p,a in ((2,1),(2,2),(2,3),(2,4),(2,5),(3,1),(3,2),(3,3),(5,2),(7,2)):
        q=p**a
        V=line_vectors(p,a)
        f=primitive_function(p,a,3)
        for c,x in product(range(q),repeat=2):
            i=label(p,a,c,x)
            if i is None:
                z+=1
            # coefficients of powers of zeta_q, multiplied modulo Phi_q
            b=Counter()
            for k,(r,s) in enumerate(V):
                m=(c*s-x*r)%q
                for j in range(1,q):
                    if j%p:
                        b[m*j%q]+=f[k]
            if i is not None:
                b[0]-=q*f[i]
            assert all(b[k]==b[k%(q//p)] for k in range(q))
            n+=1
        for a1,b1,c1,d1 in ((1,0,1,1),(0,-1,1,0),(2,1,3,2)):
            ids=[label(p,a,a1*c+b1*x,c1*c+d1*x) for c,x in V]
            assert sorted(ids)==list(range(len(V)))
            low=defaultdict(set)
            for (c,x),i in zip(V,ids):
                low[label(p,a-1,c,x)].add(label(p,a-1,*V[i]))
            assert all(len(v)==1 for v in low.values())
            w+=len(V)
    # Exponents 1, 2, and the remaining tail have masses 1/2, 1/6, 1/3.
    probs=(Fraction(1,2),Fraction(1,6),Fraction(1,3))
    T=list(product(range(3),repeat=3))
    g={q:0 for q in T}
    for j in product(range(1,4),repeat=3):
        mass=prod(probs[x-1] for x in j)
        for q in T:
            if all(x==0 or y==x for x,y in zip(q,j)):
                g[q]+=mass*prod(x*(x+1) for x in q if x)
    assert set(g.values())=={1}
    print('transforms, nonprimitive, lines permuted, exponent recoveries',n,z,w,len(g))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(571,'PrimitiveComponentsAtPrimePowers')
