"""Finite checks of masks, grouped mixed terms and affine exponent gates."""
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import sqrt
from random import Random

# 0=outer label, 1,2=two inner labels. Per-side labels all distinct.
# Size classes are independent. This verifies reciprocal external-inner
# anchors and additional matching edges, not only special equilateral cases.
perms = list(permutations(range(3)))
states = list(product(perms, repeat=2))
weighted_states = [[], []]
for side in range(2):
    for long, short in states:
        z = (long[0], short[0])
        amp = 1
        for i in (1, 2):
            amp *= ((97*(side+1) + 17*z[0] - 13*z[1]
                     + (11*i+8)*long[i] + (21*i+16)*short[i]) % 17) - 8
        weighted_states[side].append(((long, short), amp))

edges = [(size, i, j) for size in (0, 1) for i, j in product(range(3), repeat=2)]
# Representative profile includes all ext/inner anchors, plus up to two
# possible extra edges (including one that conflicts with the anchor).
masks = set()
for e in edges:
    if (e[1] == 0) == (e[2] == 0):
        continue
    for k in range(3):
        masks.update(tuple(sorted((e,) + pair)) for pair in combinations([b for b in edges if b != e], k))
nonzero = conflicts = 0
for mask in sorted(masks):
    ma = [{}, {}]
    orig = 0
    for (a, wa), (b, wb) in product(*weighted_states):
        if all(a[size][i] == b[size][j] for size, i, j in mask):
            orig += wa*wb
    for side in (0, 1):
        for (long, short), w in weighted_states[side]:
            me = (long, short)
            key = tuple(me[size][(i,j)[side]] for size, i, j in mask)
            ma[side][key] = ma[side].get(key, 0) + w
    by_pairs = sum(a*ma[1].get(k, 0) for k, a in ma[0].items())
    assert by_pairs == orig
    conflict = any(sum(s == size and (i, j)[side] == k for s,i,j in mask) > 1
                   for size, side,k in product(range(2),range(2),range(3)))
    if conflict:
        assert orig == 0
        conflicts += 1
    else:
        nonzero += 1
    # Position of a distinguished external-inner anc. in grouped vector.
    ix = next(i for i,e in enumerate(mask) if (e[1] == 0) != (e[2] == 0))
    by_p = 0
    for p in range(3):
        aa = sum(a*a for k,a in ma[0].items() if k[ix] == p)
        bb = sum(b*b for k,b in ma[1].items() if k[ix] == p)
        by_p += sqrt(aa*bb)
    assert abs(orig) <= by_p+1e-8
print("profile identity, conflict-zero, grouped absolute check", len(masks), conflicts, nonzero)

# Finite sample augmentation inequality including the exact unit-mean correction.
rng = Random(471847)
n = 0
for u, ell in product((11, 13, 17, 23), (2, 3, 4, 5)):
    sample = {(-19*pow(l,-1,u))%u: F(rng.randrange(1,6),7) for l in range(1,ell+1)}
    assert len(sample) == ell
    msum = sum(sample.values())
    B = {x:F(rng.randrange(9),7) for x in range(1,u)}
    extra = {x:B[x] / F(u,ell) for x in range(1,u)}
    val = sum(extra[x]*(sample.get(x,0)-msum/(u-1))**2 for x in extra)
    cap = 2*sum(extra[x]*w*w for x,w in sample.items()) + 2*(msum/(u-1))**2*sum(extra.values())
    assert val <= cap
    assert all(1/(1+e) <= 1 for e in extra.values())
    n+=1
print("unnormalized and unit-mean sample budget identities",n)

# Rates for the two anchor lemmas on the entire independently enlarged box.
bounds=[(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
        (".211499",".215501"),("0",".001965")]
rows=[]
for y,pi,eta,d,j in product(*[map(F,b) for b in bounds]):
    q=pi+eta; sigma=q-d-j; h=y+sigma+q-1; rho=eta-j
    v=sigma-rho; m=2*h-sigma
    rows.append((2*m-rho,2*m+h-sigma,2*rho-h,rho-h,
                 3*v+h-2*(y+sigma),3*v+h-rho-2*(y+v)))
peaks=list(map(max,zip(*rows)))
assert peaks == list(map(F,("-.053873","-.164467","-.048124","-.109773","-.192427","-.132541")))
print("short, long, own p*, cap, fixed p #573, projected fixed p #573",
      [str(p) for p in peaks], [float(p) for p in peaks])
