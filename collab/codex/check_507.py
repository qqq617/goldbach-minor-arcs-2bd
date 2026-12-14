"""The large-prime part of every witness and the weight paid by bad rows."""
from math import prod, gcd
from itertools import product
from fractions import Fraction as Q
from random import Random
from check_504 import mobius_table


def test_rationals():
    k=Q(34,25)
    e=Q(1,100000)
    a=Q(55,1000)
    b=Q(12,100)
    r,t=Q(307,1000),-Q(386,1000)
    assert (256/(256-r))**256<k and (256/(256-t))**256<k/2
    assert a-1+k*(1+2*e)-k*r < -Q(24,10000)
    assert 2*a-2+k*(1+2*e)-k*t < -Q(49,10000)
    assert 2*a-b+4*e < -Q(99,10000)
    for A in range(1,56):
        for B in range(12,50):
            assert 2*Q(A,1000)-Q(B,100)+4*e < -Q(99,10000)
    print('log powers and ordered exponent comparisons',2,55*38)


def squarefree_products(P):
    items=[(1,1)]
    for p in P:
        items += [(d*p,-w) for d,w in items]
    return items


def sample():
    rng=Random(507)
    _,ps=mobius_table(200)
    ns=mass=bad=good=one=reflection=signs=0
    for _ in range(14600):
        p=rng.choice(ps[:4])
        P=[p]+sorted(rng.sample([i for i in ps if i>p][:17],rng.randrange(2,8)))
        H=rng.choice((11,17,31))
        if _>=14500:
            p,H=2,11
            P=[p,1009,2029,5003]
        R=[q for q in P if q>=H]
        S=[q for q in P if q<H]
        large=squarefree_products(R)
        small=squarefree_products(S[1:])
        ds=[(x*y,w*z,x,w,y,z) for x,w in large for y,z in small]
        U=rng.choice(ds)[0]*rng.randrange(1,p+1)
        V=min(U,rng.choice(ds)[0]*rng.randrange(1,p+1))
        if _>=14500:
            U,V=1009+(_-14500),40
        d0=sum(w for d,w in squarefree_products(P) if V<d<=U)
        def hits(E):
            return [(d,w,x,w1,y,z) for d,w,x,w1,y,z in ds if d<=E<p*d]
        A,B=hits(U),hits(V)
        assert d0==sum(z[1] for z in A)-sum(z[1] for z in B)
        window=[(a*d,x,i) for i,E in enumerate((U,V))
                for a in (1,p) for d,w,x,*rest in ds if a*d<=E<max(p,5)*a*d]
        assert len(window)>=abs(d0)
        ns+=1
        if not window:
            continue
        mass+=len(window)
        if len({r[1] for r in window})>1:
            bad+=1
            pairs=[(a,b) for a,b in product(window,repeat=2) if a[1]!=b[1]]
            assert len(pairs)>=len(window)
            for a,b in pairs:
                assert max(a[0],b[0])>=H*gcd(a[0],b[0])
            continue
        x=window[0][1]
        w=dict(large)[x]
        def coeff(E):
            return sum(z for y,z in small if x*y<=E<p*x*y)
        assert d0==w*(coeff(U)-coeff(V))
        good+=1
        if U>max(p,5)*prod(S)*V:
            assert not (A and B)
            one+=bool(d0)
        reflection+=bool(A and B)
        signs+=int(d0<0)
    assert one and reflection and signs
    print('row tests, labels, two large parts, one large part, separated hits, two ends, negative',
          ns,mass,bad,good,one,reflection,signs)


def injection():
    n=0
    for j in range(2,9):
        for colors in product(range(3),repeat=j):
            if len(set(colors))<=1:
                continue
            pairs=[(i,next(k for k in range(j) if colors[k]!=colors[i])) for i in range(j)]
            assert len(set(pairs))==j
            n+=1
    print('finite injections',n)


def finite():
    test_rationals()
    sample()
    injection()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(507,'OneLargePartAtTheCut')
