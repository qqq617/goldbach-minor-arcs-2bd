"""Exact rational/alias audit for the native-J congruent unequal long-product residue slice."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as F
from math import gcd,isqrt

def primes(lo,hi):
    return [p for p in range(lo,hi+1) if p>=2
            and all(p%d for d in range(2,isqrt(p)+1))]

checks=Counter()
for u,r in product((11,13,17),(19,23,29)):
    c=u*r
    S=[s for s in primes(17,47) if gcd(s,c)==1]
    labels=[(x*y,{x,y}) for x,y in combinations(S,2)]
    buckets={}
    for L,tag in labels:
        buckets.setdefault(L%c,[]).append((L,tag))
    for group in buckets.values():
        for (L,Ltag),(Lp,Lptag) in combinations(group,2):
            assert L!=Lp and (L-Lp)%c==0 and Ltag.isdisjoint(Lptag)
            checks["actual_disjoint_residue_pairs"]+=1
    raw=[(k,q) for k in range(-8,9) if k for q in range(1,8)
          if gcd(k,q)==gcd(q,c)==1]
    assert 2*8*7<c
    for L,tag in labels:
        t=[k*pow(L*q,-1,c)%c for k,q in raw]
        assert len(set(t))==len(t)
        checks["primitive_pack_injectivity"]+=len(t)
        assert all((z%u==0)==(k%u==0) and (z%r==0)==(k%r==0)
                   for z,(k,q) in zip(t,raw))

P=(11,13,17,19)
R=11
fracs={F(a,p) for p in P for a in range(1,p)}
assert len(fracs)==sum(p-1 for p in P)
for a,b in combinations(fracs,2):
    d=abs(a-b);d=min(d,1-d)
    assert d>=F(1,max(P)**2)
    checks["alias_separation"]+=1

for U in (1,2,5,11,29,121,361,997):
    for j in range(0,317,3):
        x=F(j,317)
        def hit(q,t):
            return min(abs(x-F(t,q)),1-abs(x-F(t,q)))<=F(1,U)
        others=sum(F(sum(hit(p,a) for a in range(1,p)),p) for p in P)
        assert others <= 4*(F(1,R)+F(R,U))
        checks["uniform_alias_overlap"]+=1
        for p,pp in combinations(P,2):
            for d in (p,pp,p*pp):
                assert F(sum(hit(d,a) for a in range(d)),d)<=F(1,d)+F(2,U)
                checks["single_mark_alias_norm"]+=1

for h,d in product(range(-231,232),(7,11,13,77,91,143)):
    fs=Counter((j*h)%d for j in range(d))
    g=gcd(h,d)
    assert fs==Counter({a:g for a in range(0,d,g)})
    if h%d==0:
        assert fs=={0:d}
    else:
        # Positive repetitions of all the roots of unity of order d/g:
        # their complex sum vanishes, irrespective of an overall phase.
        assert len(fs)==d//g>1
    checks["exact_filter_even_on_finite_low_band"]+=1
assert min(checks.values())>0
print("exact integer/alias cells:",dict(checks))

M={}
for n,r,l,b,a,q in product(*(tuple(map(F,s.split())) for s in (
        ".25995 .26005",".29989 .300185",".199815 .20006",
        ".06245 .0625","0 .00262",".5624 .5625"))):
    C=n+r;P=b-a;v=r+a;s=r+b;h=n+s+q-1;d=r-n
    cap=h+(P-b-s)/2
    U=a+P+C+b-h-v
    raw=2*a+max(-l,a+h-v,2*h-C-P+2*max(0,U-(F(".25")-F(".001"))*C),
                 2*h-P-2*b-C/2,P-n/2,3*P+2*b-2*h,a+b-h,
                 P+2*b-2*h)
    resid=d+max(raw,-n,-r)
    one_mark=(d-P+max(resid,d-P))/2
    two_mark=d-P
    H=h+F(".005")
    low=max(H-l+resid,d-l)
    low_mark=max(H-l+one_mark,d+P-l)
    local=d-n/2
    candidates=dict(L_collision_integer=v+h-b+P+2*a-C,
        same_residue_W=cap+resid/2,mark_union_W=cap+one_mark/2,
        both_mark_W=cap+two_mark/2,low_W=cap+low/2,
        low_mark_W=cap+low_mark/2,local_W=cap+local/2)
    for k,z in candidates.items():M[k]=max(M.get(k,-10),z)
assert M["same_residue_W"]==F("-.004975")
assert M["mark_union_W"]==F("-.0061575")
assert M["both_mark_W"]==F("-.0072900")
assert M["low_W"]==F("-.0098150")
assert M["low_mark_W"]==F("-.0109475")
assert M["local_W"]==F("-.0410525")
assert max(M.values())<0
print("64 corners:",M)
