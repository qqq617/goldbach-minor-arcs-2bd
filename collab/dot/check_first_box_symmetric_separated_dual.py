"""Finite checks for symmetric first-box Poisson and primitive projections."""
from cmath import exp
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, floor, gcd, pi, prod
from random import Random

P = (5,7,11,13)
D = prod(P)
rng = Random(20261216)

def e(q, z):
    return exp(2j*pi*((z % q)/q))

def close(x,y):
    assert abs(x-y) <= 5e-10*max(1,abs(x),abs(y)), (x,y)

def crt(residues):
    return sum(a*(D//p)*pow(D//p,-1,p) for p,a in zip(P,residues)) % D

def in_class(a,d,M):
    a %= d
    return range(a+d*ceil((-M-a)/d),a+d*(floor((M-a)/d)+1),d)

crt_count = dual_checks = phase_count = 0
for u, ell, A in ((2,1,3),(3,2,5),(4,3,5),(6,5,11)):
    if gcd(u, D) != 1:
        continue
    Z0 = -A*pow(ell,-1,u) % u
    ui = pow(u,-1,D)
    uiD = pow(D,-1,u)
    for y in range(-2*u*D,2*u*D,37):
        # Exact rational phases mod 1 verify reciprocal signs.
        assert (Q(y*Z0*ui,D)-Q(y*Z0,u*D)+Q(y*Z0*uiD,u)).denominator == 1
        assert (Q(-y*Z0*uiD,u)-Q(A*y*pow(ell*D,-1,u),u)).denominator == 1
        phase_count += 1
    for _ in range(12):
        vr = tuple(rng.randrange(-3,4) for _ in range(4))
        vv = crt(vr)
        rscale = rng.uniform(4,12)
        zscale = rng.uniform(60,240)
        rshift = rng.randrange(-15,15)
        zshift = rng.randrange(-190,190)
        lhs = 0
        for r0 in range(-ceil(8*rscale), ceil(8*rscale)+1):
            r = r0+rshift
            t0 = (r*vv-Z0*ui)%D
            for zz in in_class(Z0+u*t0-zshift,u*D,8*zscale):
                Z = zz+zshift
                assert (ell*Z+A)%u == 0
                assert all((Z-u*r*v)%p==0 for p,v in zip(P,vr))
                assert all(not (r%p==0 and Z%p!=0) for p in P)
                crt_count += 1
                lhs += exp(-pi*((r0/rscale)**2+(zz/zscale)**2))
        rhs = 0j
        for y in range(-ceil(8*u*D/zscale),ceil(8*u*D/zscale)+1):
            for J in in_class(y*vv,D,8*D/rscale):
                assert all((J-y*v)%p==0 for p,v in zip(P,vr))
                phase = e(u, A*y*pow(ell*D,-1,u))
                factor = exp(-2j*pi*Q(rshift*J,D)+2j*pi*Q(zshift*y,u*D))
                rhs += phase*factor*exp(-pi*((rscale*J/D)**2+(zscale*y/(u*D))**2))
        close(lhs,rhs*rscale*zscale/(u*D))
        dual_checks += 1

# Exact Gaussian-integer arithmetic after scaling Q_i by p_i: p_i*1_lock - 1.
# The old and projected unrestricted complete products agree. Graph-restricted
# projected sums cannot drop the mean terms; they keep them by finite IE.
edges = tuple(combinations(range(4),2))
projected = 0
for case in range(14):
    c,z = rng.randrange(1,600), rng.randrange(1,600)
    delta = case%2
    V = (-2,-1,0,1,2)
    table = []
    for i in range(4):
        vals = [complex(rng.randrange(-2,3),rng.randrange(-2,3)) for v in V[:-1]]
        vals.append(-sum(vals))
        assert sum(vals)==0
        table.append(dict(zip(V,vals)))
    def weight(v):
        return prod(table[i][v[i]] for i in range(4))
    def apply(v, axes):
        return prod(P[i]*int((z-c*v[i])%P[i]==0) if axes>>i&1 else -1 for i in range(4))
    def direct(v):
        return prod(P[i]*int((z-c*v[i])%P[i]==0)-1 for i in range(4))
    assert sum(weight(v)*direct(v) for v in product(V,repeat=4)) == sum(
           weight(v)*apply(v,15) for v in product(V,repeat=4))
    for n in (1,2,3,4,5,6):
        for E in combinations(edges,n):
            def keep(v):
                return all(abs(v[i]-v[j])<=delta for i,j in E)
            data = tuple(v for v in product(V,repeat=4) if keep(v))
            old = sum(weight(v)*direct(v) for v in data)
            new = sum(sum(weight(v)*apply(v,axes) for v in data) for axes in range(16))
            assert old == new
            projected += 1

axes = 0
for y,J in product(range(-40,41),repeat=2):
    if gcd(y,D)==1:
        vr = tuple(J*pow(y,-1,p)%p for p in P)
        assert (gcd(J,D)==1) == all(vr)
        axes += 1
        continue
    for p in P:
        if y%p==0:
            # Divisibility impossible if J != 0; otherwise the complete
            # high-pass sum over all its slopes vanishes (toy signed weights).
            weights = [(-1)**v for v in range(p-1)] + [0]
            assert sum(w for v,w in enumerate(weights) if (J-y*v)%p==0)==0
            axes += 1

corners = product((Q(".28995"),Q(".29005")),(Q(".29989"),Q(".300185")),
                  (Q(".5624"),Q(".5625")))
max_fake,max_single = Q(-1),Q(-1)
for z,s,q in corners:
    f,v = z+s-q, 1-z-q
    max_fake=max(max_fake,2*v-f-s)
    max_single=max(max_single,Q(".0025")-v/2+(s-z)/2)
assert max_fake==Q("-.03203") and max_single<Q("-.06")
print(f"{dual_checks} Gaussian double Poisson, {phase_count} exact reciprocity, {crt_count} primal CRT")
print(f"{projected} signed projection graphs, {axes} dual axes; max fake {float(max_fake)}, small v {float(max_single)}")
