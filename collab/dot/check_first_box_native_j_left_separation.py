"""Exact finite audit for the native-J circular left-support deletion."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, gcd


def primes(lo, hi):
    return [n for n in range(max(lo, 2), hi + 1)
            if all(n % d for d in range(2, isqrt(n) + 1))]


counts = dict(contexts=0, pairs=0, near=0, wraps=0, zeros=0,
              removed=0, surviving=0, row_orthogonality=0, crt=0)
L = 9
for A, u, r in product((2000072000198, 2000182002602, 2000326011618),
                       primes(73, 149), primes(151, 271)):
    if gcd(A, u*r) != 1:
        continue
    assert A > L * u*u and 2*L < r
    c = u*r
    tuples = [(l, g, u-l*g) for l in primes(13, 41)
              for g in range(1, 9) if u-l*g in primes(13, u-1)
              and g < u-l*g]
    if not tuples:
        continue
    assert all(l*l > u and gcd(g,d) == 1 for l,g,d in tuples)
    weights = [(-1)**i*(i+1) for i in range(len(tuples))]
    x = [A*g*pow(d, -1, c) % c for l,g,d in tuples]
    assert len(set(x)) == len(x)
    assert all(gcd(z, c) == 1 for z in x)
    bad, count_bad = set(), set()
    for i, k in combinations(range(len(x)), 2):
        _,g,d = tuples[i]
        _,gp,dp = tuples[k]
        counts["pairs"] += 1
        delta = (x[i] % r) - (x[k] % r)
        j = (delta + r//2) % r - r//2
        D = g*dp-gp*d
        assert D and abs(A*D) > L*d*dp
        # Test even those j whose size is large before circular recentering.
        assert (A*D-j*d*dp) % r == 0
        witnesses = [s for s in range(-L, L+1) if (A*D-s*d*dp) % r == 0]
        assert witnesses == ([j] if abs(j) <= L else [])
        if witnesses:
            count_bad.update((i,k))
        if abs(j) <= L:
            bad.update((i,k))
            counts["near"] += 1
            counts["wraps"] += (delta != j)
            counts["zeros"] += (j == 0)
    assert bad == count_bad
    rows = {}
    for i,z in enumerate(x):
        if i in bad:
            continue
        l,g,d = tuples[i]
        assert z % u == (-A*pow(l,-1,u)) % u
        rows.setdefault(z % u, {})[z % r] = weights[i]
        assert len({k*z % u for k in range(u)}) == u
        assert len({k*z % r for k in range(r)}) == r
        for lam,gam in ((1,1), (u-1,1), (3,r-4)):
            t = (lam*r+gam*u) % c
            assert (t*z-r*lam*(z%u)-u*gam*(z%r)) % c == 0
            counts["crt"] += 1
    kept = list(set(range(len(x))) - bad)
    assert sum(map(len, rows.values())) == len(kept)
    for i,k in combinations(kept, 2):
        dist = (x[i]-x[k]) % r
        assert min(dist, r-dist) > L
    for row,srow in combinations(rows.values(), 2):
        assert sum(a*srow.get(col, 0) for col,a in row.items()) == 0
        counts["row_orthogonality"] += 1
    counts["contexts"] += 1
    counts["removed"] += len(bad)
    counts["surviving"] += len(kept)

assert min(counts.values()) > 0
print("finite exact cells:", counts)

W = F(".0315")
out = {name: -10 for name in ("cap", "separation", "W_gap",
                                "unique_j", "nonzero_height", "injective_CRT")}
corners = 0
for n,r,l,b,a,q in product(*(tuple(map(F, s.split())) for s in (
        ".25995 .26005", ".29989 .300185", ".199815 .20006",
        ".06245 .0625", "0 .00262", ".5624 .5625"))):
    h=n+r+b+q-1
    p=b-a
    s=r+b
    f=n-l
    cap=h+(p-b-s)/2
    gap=cap+(n+W-r)/2
    assert gap == 3*n/2+q-1+(b-a+W)/2
    for name,val in (("cap",cap),("separation",n+W-r),("W_gap",gap),
                     ("unique_j",W-r),("nonzero_height",W-(1-2*n)),
                     ("injective_CRT",f+n-(n+r))):
        out[name]=max(val,out[name])
    corners+=1
assert corners==64 and out["cap"]==F(".0038925")
assert out["separation"]==F("-.00834") and out["W_gap"]==F("-.000425")
assert out["cap"]+out["separation"]/2==F("-.0002775")
assert max(out[k] for k in ("unique_j","nonzero_height","injective_CRT"))<0
print("correlated corners:", corners, out)
