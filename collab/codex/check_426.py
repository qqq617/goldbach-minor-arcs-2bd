"""Exact tests for the residue classes, centers and short character sums in 426."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, lcm


def phi(n):
    return sum(1 for j in range(n) if gcd(j,n)==1)


def divisors(m):
    return [d for d in range(1,m+1) if m%d==0]


def strip():
    total=0
    repeated=0
    nonunit=0
    for d,j,k,g in product((1,2,3,5,6,7,10),range(1,20),range(1,14),range(1,13)):
        if gcd(d,j*k*g)>1 or gcd(k,g)>1:
            continue
        l=d*(j//gcd(j,g))
        for n in range(1,146):
            assert (g*n%d==0 and g*n%j==0)==(n%l==0)
            assert (g*n%d==0 and g*n%(j*k)==0)==(n%(l*k)==0)
            total+=1
            nonunit+=gcd(j,g)>1 and n%l==0
            repeated+=gcd(j,k)>1 and n%(l*k)==0
    print("divisibility tests",total,"with hits sharing (j,g)",nonunit,"(j,k)",repeated)


def centers():
    cnt=mixed=0
    for j,k in product(range(1,17),range(1,14)):
        f=phi(j*k)
        p=phi(j)
        for n in range(1,3*j*k+1):
            m=1009-n
            true=int(m%(j*k)==0)
            x=int(gcd(n,j*k)==1)
            y=int(gcd(n,j)==1)
            b=int(m%j==0)
            lhs=true-F(x,f)
            tail=F(y,p*k)-F(x,f)
            rhs=true-F(b,k)+(b-F(y,p))/k+tail
            assert lhs==rhs
            assert abs(tail)<=F(1,p*k)*(F(k*p,f)-1+int(gcd(n,k)>1))
            cnt+=1
            mixed+=gcd(j,k)>1
    print("center identities",cnt,"with (j,k)>1",mixed)


def records():
    u=(2,3,5,7,11,13,17,19)
    subsets=[frozenset(t) for r in range(len(u)+1) for t in combinations(u,r)]
    value={s:((3+sum(s))**2%19-9) * (len(s.intersection(u[:3]))==1) for s in subsets}
    coeff={s:sum((-1)**len(s-t)*value[t] for t in subsets if t<=s) for s in subsets}
    for s in subsets:
        assert sum(coeff[t] for t in subsets if t<=s)==value[s]
        assert abs(coeff[s])<=9*2**len(s)
    print("record inversions",len(subsets))


def groups():
    primes=(5,7,11,13,17)
    total=coinc=0
    for q in (1,2,4,8,12,18,35,42,49,64,77,120,210):
        a=[p for p in primes if gcd(p,q)==1]
        for r in (1,2,3,4):
            poly=Counter()
            for t in product(a,repeat=r):
                n=c=1
                for p in t:
                    n*=p
                    c*=p%3-1
                poly[n]+=c
            if not poly:
                continue
            assert sum(c*c for c in poly.values())<=factorial(r)*len(a)**r
            reduced=Counter()
            for n,c in poly.items():
                reduced[n%q]+=c
            assert phi(q)*sum(c*c for c in reduced.values()) <= (
                q+max(poly))*sum(c*c for c in poly.values())
            total+=1
        m=13*q+9
        table=[((n+5)**3%17-8) for n in range(1,m+1)]
        target=sum(sum(table[n-1] for n in range(1,m+1) if n%q==i)**2 for i in range(q))
        assert target<=(1+F(m,q))*sum(c*c for c in table)
        energy=0
        for g in divisors(q):
            mod=q//g
            vals=Counter()
            for v in range(1,m//g+1):
                if gcd(v,mod)==1:
                    vals[v%mod]+=table[g*v-1]
            energy+=sum(c*c for c in vals.values())
            coinc+=len(vals)
        assert energy==target
    print("moment projections",total,"gcd classes",coinc)


def finite():
    strip()
    centers()
    records()
    groups()
    assert F(1,9)-F(39,300)==-F(17,900)
    assert F(389,3000)-F(1001,9000)-F(1,1000)>F(17,1000)
    for Q in (1,4,6,9,12,18):
        for l,k in product(range(1,12),repeat=2):
            if gcd(k,Q)!=1:
                continue
            t=lcm(Q,l*k)
            assert k*sum(gcd(n,Q)==1 and n%(l*k)==0 for n in range(t))==sum(
                gcd(n,Q)==1 and n%l==0 for n in range(t))
    print("principal-character periods and rational margins OK")


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(426,'ShiftClasses')
