"""Exact finite support/majorant audit for the native-J two-coordinate cut."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt


def primes(lo, hi):
    return [x for x in range(max(lo, 2), hi+1)
            if all(x % d for d in range(2, isqrt(x)+1))]


def wrap(a, p):
    return (a+p//2) % p-p//2


def bound_rows(xs, p, M, L):
    vals = tuple(xs)
    assert len(set(vals)) == len(vals)
    H = sum((F(1, j) for j in range(1, p//L+2)), F(0))
    for x in vals:
        distances = [abs(wrap(x-y,p)) for y in vals if x!=y]
        assert all(d > L for d in distances)
        assert all(sum(j*L <= d < (j+1)*L for d in distances) <= 2
                   for j in range(1,p//L+1))
        assert M+sum((min(M,F(p,2*d)) for d in distances),F(0)) <= M+F(p,L)*H


N = dict(row_pairs=0, u_bad=0, u_wrap=0, original=0, r_bad=0,
         intersection=0, cleaned=0, different_support=0, rows=0,
         coordinate_checks=0)
Us, Rs = primes(73,149), primes(151,241)
ells = primes(13,41)
left_primes=set(primes(11,149))
Lu,Lr=3,5
for A,u in product((2000072000198,2000182002602,2000326011618,2000072000220,
                       2000072000258,2000072000346,2000072000330),Us):
    if gcd(A,u)>1:
        continue
    P_i=[l for l in ells if l<u and any(u-l*g in left_primes
                                        for g in range(1,9))]
    X={l:(-A*pow(l,-1,u)) % u for l in P_i}
    Ub=set()
    assert A>Lu*max(P_i,default=1)**2
    for l,lp in combinations(P_i,2):
        N["row_pairs"]+=1
        j=wrap(X[l]-X[lp],u)
        locks=[s for s in range(-Lu,Lu+1)
                 if (A*(l-lp)-s*l*lp) % u==0]
        assert locks==([j] if abs(j)<=Lu else [])
        for s in locks:
            assert A*(l-lp)-s*l*lp!=0
        if locks:
            Ub.update((l,lp))
            N["u_wrap"]+=(j!=X[l]-X[lp])
    N["u_bad"]+=len(Ub)
    for r in Rs:
        c=u*r
        if gcd(A,c)!=1:
            continue
        triples=[(l,g,u-l*g) for l in P_i for g in range(1,9)
                 if u-l*g in left_primes and g<u-l*g]
        x=[A*g*pow(d,-1,c)%c for l,g,d in triples]
        iu={i for i,(l,g,d) in enumerate(triples) if l in Ub}
        ir={i for i,y in enumerate(x) if any(i!=k and abs(wrap(y-z,r))<=Lr
                                             for k,z in enumerate(x))}
        for name,val in (("original",len(x)),("r_bad",len(ir)),
                         ("intersection",len(iu&ir))):
            N[name]+=val
        keep=set(range(len(x)))-(iu|ir)
        assert len(keep)+len(iu)+len(ir-iu)==len(x)
        assert len(set(x))==len(x)
        rows={}
        for i in keep:
            l,g,d=triples[i]
            assert X[l]==x[i]%u and gcd(x[i],c)==1
            rows.setdefault(X[l],set()).add(x[i]%r)
            for lam,gam in ((1,1),(u-2,r-2)):
                t=(r*lam+u*gam)%c
                assert (t*x[i]-r*lam*X[l]-u*gam*(x[i]%r))%c==0
                N["coordinate_checks"]+=1
        assert sum(map(len,rows.values()))==len(keep)
        bound_rows(rows,u,7,Lu)
        for rr in rows.values():
            bound_rows(rr,r,11,Lr)
        N["cleaned"]+=len(keep)
        N["rows"]+=len(rows)
        N["different_support"]+=any(len(i)!=len(j)
                                     for i,j in combinations(rows.values(),2))
assert min(N.values())>0
print("exact finite support and majorant cells:",N)

U=F(".0516"); L=F(".0315")
M={}
for n,r,l,b,a,q in product(*(tuple(map(F,s.split())) for s in (
        ".25995 .26005",".29989 .300185",".199815 .20006",
        ".06245 .0625","0 .00262",".5624 .5625"))):
    h=n+r+b+q-1; S=r+b; p=b-a
    base=h+(p-b-S)/2
    u_delete=(U+l-n)/2
    r_delete=(L+n-r)/2
    assert base+u_delete==(n+r+l+b-a+U)/2+q-1
    for key,z in dict(base=base,u_delete=u_delete,u_total=base+u_delete,
                      r_total=base+r_delete,integer_gap=U-(1-2*l),
                      wrap_gap=U-n).items():
        M[key]=max(M.get(key,-10),z)
assert M["u_total"]==F("-.0003025")
assert M["base"]+M["u_delete"]==F("-.0002525")
assert M["r_total"]==F("-.000425")
assert M["integer_gap"]<0 and M["wrap_gap"]<0
print("64 original closed corners:",M)
