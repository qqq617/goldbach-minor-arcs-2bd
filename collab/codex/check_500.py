"""Upper products, crossing and local factors for 500."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import prod,comb,gcd
from random import Random
from functools import lru_cache
from check_493 import ds


@lru_cache(maxsize=None)
def primes(n):
    return tuple(p for p in ds(n) if len(ds(p))==2)


def local():
    p_all=(2,3,5,7,11)
    R=prod(p_all)
    trials=classes=0
    for A in (2,6,28,30,66,154,210):
        for w in (1,3,5,7,9,11,15):
            if gcd(w,A)!=1:continue
            for r,b in ((13,17),(19,23)):
                x0=A*pow(b*w,-1,r)%r
                bad={p:set() for p in p_all}
                for p,x in product(p_all,range(11)):
                    if x>=p or w%p==0:continue
                    c=w*(x0+r*x)
                    if c%p==0 or (A-b*c)%p==0:bad[p].add(x)
                for p,s in bad.items():
                    assert len(s)==(0 if w%p==0 else 1+(A%p!=0))
                factors=prod(Q(p-len(bad[p]),p) for p in p_all)
                base=Q(1,2)*prod(1-Q(2,p) for p in p_all[1:])
                assert factors==base*prod(Q(p-1,p-2) for p in primes(A) if p>2)*prod(
                    Q(p,p-2) for p in primes(w))
                rows=[sum(x%p in bad[p] for p in p_all) for x in range(R)]
                assert rows.count(0)==R*factors
                classes+=R
                trials+=1
    print('local tables and complete periods',trials,classes)


def bonnet(n,m):
    return sum((-1)**i*comb(n,i) for i in range(2*m+1))


def shells():
    rng=Random(15001)
    pp=(2,3,5,7,11,13,17,19,23,29,31,37,41)
    sizes=(5,5,3)
    cnt=0
    for _ in range(150):
        p=list(pp)
        rng.shuffle(p)
        den={t:rng.randint(0,min(2,t-1)) for t in p}
        main=actual=direct=Q(1)
        for i,a in enumerate(sizes):
            T=p[:a];p=p[a:]
            order=i+1
            exact=prod(1-Q(den[t],t) for t in T)
            upper=sum((-1)**j*prod(Q(den[t],t) for t in d)
                      for j in range(2*order+1) for d in combinations(T,j))
            total=Q(0)
            for mask in product((0,1),repeat=a):
                b=bonnet(sum(mask),order)
                assert b>=int(not any(mask))
                total+=b*prod(Q(den[t] if f else t-den[t],t) for t,f in zip(T,mask))
                cnt+=1
            assert total==upper>=exact>0
            main*=upper;actual*=exact;direct*=total/exact
        assert main==actual*direct>=actual
    S=Q(0)
    for j in range(100):
        assert S==8-Q(4*(j+2),2**j)<8
        S+=Q(2*(j+1),2**j)
    print('shell configurations and budgets',cnt,100)


def crossing():
    rng=Random(50100)
    g={p:Q(rng.randint(0,20),10) for p in range(2,181)}
    trials=stops=hits=0
    for c in range(2,22000):
        w=rng.choice(ds(c))
        z=rng.randint(3,180)
        cut=rng.randint(2,70)
        d=1
        small=[p for p in sorted(primes(c)) if p<=z and w%p]
        for p in small:
            d*=p
            if d>cut:break
        assert d<=cut*z and gcd(w,d)==1 and c%(w*d)==0,(c,w,d,cut,z,small,primes(c))
        if d>cut:
            stops+=1
            p=max(primes(d))
            j=0
            while p**(2**(j+1))<=z:j+=1
            assert p**(2**j)<=z<p**(2**(j+1))
            assert all(t**(2**(j+1))>z for t in small if d%t)
        else:
            assert all(d%t==0 for t in small)
        excess=[t for t in primes(c) if (d*w)%t!=0]
        K=lambda x:prod(g.get(p,2) for p in primes(x))
        assert K(c)<=K(w)*K(d)*2**len(excess)
        hits+=len(excess)
        trials+=1
    print('prefix rows, crossings, remaining factors',trials,stops,hits)


def finite():
    local()
    shells()
    crossing()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(500,'PositiveProductsOnThePrimeRow')
