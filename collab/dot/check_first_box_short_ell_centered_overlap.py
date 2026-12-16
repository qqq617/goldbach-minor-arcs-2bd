"""Explicitly check centered overlap bookkeeping with complex toy row tables."""
from itertools import product, combinations
import numpy as np

rng = np.random.default_rng(611)
m, n, r, y = 4, 2, 3, 5
xunit = range(1,7)
Z=rng.normal(size=(r,len(xunit),y,m,n))+1j*rng.normal(size=(r,len(xunit),y,m,n))
labels=list(product(range(n),repeat=m))
B={}
def center(v):
    return v-v.mean(axis=1,keepdims=True)

for a in labels:
    X=np.ones(Z.shape[:3],complex)
    for k,i in enumerate(a):
        X*=Z[:,:,:,k,i] if k<2 else Z[:,:,:,k,i].conj()
    B[a]=center(X.sum(axis=2))

def pair(a,b):
    return sum(np.vdot(B[b][j],B[a][i]) for i,j in product(range(r),repeat=2) if i!=j)

sets=[frozenset(s) for k in range(m+1) for s in combinations(range(m),k)]
for J in sets:
    exact=sum(pair(a,b) for a,b in product(labels,repeat=2)
              if frozenset(i for i in range(m) if a[i]==b[i])==J)
    incl=0j
    for K in sets:
        if not J<=K:
            continue
        val=sum(pair(a,b) for a,b in product(labels,repeat=2) if all(a[k]==b[k] for k in K))
        # Compute the centered Gram through aggregated shared-color rows instead.
        aggregate=0j
        for v in product(range(n),repeat=len(K)):
            rows=sum(B[a] for a in labels if tuple(a[k] for k in sorted(K))==v)
            aggregate+=np.vdot(rows.sum(0),rows.sum(0))-np.vdot(rows,rows)
        assert np.isclose(val,aggregate)
        incl+=(-1)**(len(K)-len(J))*aggregate
    assert np.isclose(exact,incl)
print("checked all 16 overlap patterns and equivalent centered shared-color Gram")

# For the opposite-axis intersections use actual labeled primes indexed by
# color/position, and exclude own-r incidences exactly as in the right table.
rprime=(0,2,6)
for i, p in enumerate(rprime):
    Z[i,:,:,p//n,p%n]=0
for a in labels:
    X=np.ones(Z.shape[:3],complex)
    for k,i in enumerate(a):
        X*=Z[:,:,:,k,i] if k<2 else Z[:,:,:,k,i].conj()
    B[a]=center(X.sum(axis=2))

def rows(K,v):
    return [a for a in labels if tuple(a[k] for k in sorted(K))==v]

for J in sets:
    for i,j in product(range(m),repeat=2):
        direct=[0j,0j]
        for a,b in product(labels,repeat=2):
            if any(a[k]!=b[k] for k in J):
                continue
            for k,l in product(range(r),repeat=2):
                if k!=l and rprime[k]==n*i+b[i]:
                    val=np.vdot(B[b][l],B[a][k])
                    direct[0]+=val
                    if rprime[l]==n*j+a[j]:
                        direct[1]+=val
        agg=[0j,0j]
        for v in product(range(n),repeat=len(J)):
            subset=rows(J,v)
            for k,l in product(range(r),repeat=2):
                if k==l:
                    continue
                right=sum((B[b][l] for b in subset if rprime[k]==n*i+b[i]), start=np.zeros(len(xunit),complex))
                left=sum(B[a][k] for a in subset)
                agg[0]+=np.vdot(right,left)
                left=sum((B[a][k] for a in subset if rprime[l]==n*j+a[j]), start=np.zeros(len(xunit),complex))
                agg[1]+=np.vdot(right,left)
        np.testing.assert_allclose(agg,direct,atol=1e-9)
        if i in J:
            np.testing.assert_allclose(direct,0,atol=1e-9)
        if j in J:
            np.testing.assert_allclose(direct[1],0,atol=1e-9)
print("checked 256 at-least-J mixed intersection patterns for each opposite-axis model")
