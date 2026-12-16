from fractions import Fraction as F
from itertools import product
from math import gcd

# Same deliberately independent outward hull as the preceding row notes.
limits = [
    ("0.266975", "0.267177"), ("0.498325", "0.498527"),
    ("0.061649", "0.061851"), ("0.211499", "0.215501"), ("0", "0.001965"),
]
rows = []
for corner in product(*[[F(a), F(b)] for a,b in limits]):
    y, pi, eta, d, j = corner
    L = d+j
    v = pi-d
    r = eta-j
    s = v+r
    h = y+s+pi+eta-1
    f = y-L
    rows.append({
        "F^-1": -f, "density R/F": f-r, "unit a": h-min(y,v),
        "principal": s+h-y-v,
        "RH/S": r+h-s, "H^2/(RN^2)": 2*h-r-2*y,
        "RH^2/S^2": r+2*h-2*s,
        "H^2/(FS)": 2*h-f-s, "H^3/(FRN^2)": 3*h-f-r-2*y,
        "VH^2/(FS^2)": v+2*h-f-2*s,
        "H^2/(VR^4)": 2*h-v-4*r, "H^3/(N^2R^4)": 3*h-2*y-4*r,
    })
for label in rows[0]:
    v = max(row[label] for row in rows)
    assert v < 0, (label,v)
    print(label, f"{float(v):.8f}", v)

phase_tests = 0
for u, bp, bq, A, Q in [(17,11,7,5,13),(19,23,7,3,29),(31,17,11,2,13)]:
    r = bp*bq
    for b in (1,bp,bq,r):
        r0 = r//b
        c = u*b
        for l in range(1,u):
            x_u = -A*pow(r0*l,-1,u)%u
            y_u = x_u*pow(b,-1,u)%u
            classes = [x_u+k*u for k in range(b)]
            assert len({x%b for x in classes}) == b
            assert {x for x in classes if x%b == 0} == {b*y_u}
            for Delta in range(-2*r,2*r):
                D = Delta*pow(Q,-1,c)
                if b == 1 or Delta%b == 0:
                    target = (-A*Delta*pow(r*l*Q,-1,u)%u)*b
                    assert all(x*D%c == target for x in classes)
                else:
                    n = b//gcd(b,Delta)
                    residues = [x*D%c for x in classes]
                    assert len(set(residues)) == n
                    assert all(residues.count(t)==b//n for t in set(residues))
                    assert all((t-residues[0])%(c//n)==0 for t in residues)
                assert (b*y_u*D)%c == b*(y_u*Delta*pow(Q,-1,u)%u)
                phase_tests += 1

density_tests = 0
for u,P,L in [(97,40,31),(103,37,49),(109,55,70)]:
    factors = {n:[(p,l) for p in range(P,2*P) for l in range(-L,L+1) if l and p*l==n]
               for n in range(-2*P*L,2*P*L+1)}
    for a in range(1,u):
        # Tests exact partition into integer lifts; actual primes are a subset.
        found = [(p,l) for p in range(P,2*P) for l in range(-L,L+1)
                      if l and p*l%u == a]
        want = [pair for n, pairs in factors.items() if n%u==a for pair in pairs]
        assert sorted(found)==sorted(want)
        assert len(found) <= (1+4*P*L//u)*max(map(len,factors.values()))
        density_tests += 1
print("CRT cases",phase_tests,"density buckets",density_tests)
