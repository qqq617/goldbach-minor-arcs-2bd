"""Exact checks of vector masks and disjoint interval layers in 011–012."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from random import Random
from check_shift import divisors, mu, phi

rnd = Random(0x012154)
cnt = Counter()


def check(condition, label, *data):
    if not condition:
        raise ArithmeticError((label, data))
    cnt[label] += 1


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def vector_mask():
    for _ in range(630):
        d = rnd.randrange(2,22)
        u = [rnd.randrange(-7,8) for _ in range(d)]
        v = [rnd.randrange(-7,8) for _ in range(d)]
        mask = [rnd.randrange(2) for _ in range(d)]
        val = dot([a*t for a,t in zip(u,mask)], v)
        check(val**2 <= dot(u,u)*dot(v,v), "Cauchy for coordinate masks")
        vectors = [[rnd.randrange(-9,10) for _ in range(d)] for _ in range(9)]
        weights = [rnd.randrange(-7,8) for _ in vectors]
        combined = [dot(col, weights) for col in zip(*vectors)]
        gram = sum(a*b*dot(x,y) for a,x in zip(weights,vectors)
                   for b,y in zip(weights,vectors))
        check(gram == dot(combined,combined), "vector contraction")
        # These data force real duplication inside one e-column.
        j1 = [(1,5),(0,4)] + [sorted(rnd.sample(range(17),2)) for _ in range(d-2)]
        j2 = [(0,8),(3,7)] + [sorted(rnd.sample(range(17),2)) for _ in range(d-2)]
        joint = sum(u[c]*v[c]*sum(int(l1<=b<r1 and l2<=b<r2) for b in range(17))
                    for c,((l1,r1),(l2,r2)) in enumerate(zip(j1,j2)))
        separate = sum(dot([u[c]*int(lo<=b<hi) for c,(lo,hi) in enumerate(j1)],
                           [v[c]*int(lo<=b<hi) for c,(lo,hi) in enumerate(j2)])
                       for b in range(17))
        check(joint==separate, "two independent prime windows per coordinate")


def blocks(a,b):
    # Half-open ranks. Once a parent fails it necessarily crosses a boundary.
    for l in range(max(1,b.bit_length())):
        h = 1<<l
        for j in range((a+h-1)//h,b//h):
            if (j//2)*(2*h) < a or (j//2+1)*(2*h) > b:
                yield l,j


def decomposition():
    for b in range(1,144):
        for a in range(b):
            keys = list(blocks(a,b))
            cells = [(j<<l)+i for l,j in keys for i in range(1<<l)]
            check(sorted(cells)==list(range(a,b)), "unique maximal cover",a,b,keys)
            check(len({(l,j%2) for l,j in keys})==len(keys),
                  "one block per parity per layer",a,b,keys)
    for _ in range(380):
        cuts = sorted(rnd.sample(range(128), 12))
        bands = list(zip(cuts[::2],cuts[1::2]))
        layers = {}
        gamma = [rnd.randrange(-5,6) for _ in bands]
        values = [rnd.randrange(-10,11) for _ in range(128)]
        old = sum(t*sum(values[a:b]) for t,(a,b) in zip(gamma,bands))
        for t,(a,b) in zip(gamma,bands):
            for l,j in blocks(a,b):
                row = layers.setdefault((l,j%2),{})
                check(j not in row, "disjoint coordinate keys", a,b,l,j)
                row[j] = t
        total = 0
        for (l,_), coeff in layers.items():
            check(sum(t*t for t in coeff.values()) <= dot(gamma,gamma),
                  "cell assignment preserves mass")
            total += sum(t*sum(values[j<<l:(j+1)<<l]) for j,t in coeff.items())
        check(old==total, "reconstruction for disjoint Mobius intervals")


def boundary():
    for _ in range(720):
        A = rnd.randint(56,1000)
        U = rnd.randint(1,22)
        D = rnd.randint(2,33)
        M = rnd.randint(1,D)
        delta = F(1,rnd.randint(2,16))
        err = 0
        for e in range(1,U+1):
            z = rnd.randint(M,D)
            width = int(z*delta)
            labels = sum(1 for d in range(z,min(z+width,D)+1)
                         for n in range(d,A,d) if (A-n)%e == 0)
            rhs = D + sum(A*(delta+min(1,F(h,M)))/e for h in divisors(gcd(A,e)))
            check(labels <= rhs, "one variable d band", A, U,D,M,e,z,labels,rhs)
            err += labels
        harmonic = sum(F(1,j) for j in range(1,U+1))
        tau = sum(F(1,e)*len(tuple(divisors(e))) for e in range(1,U+1))
        upper = U*D+A*delta*tau + A*harmonic*sum(F(1,max(h,M)) for h in divisors(A))
        check(err<=upper,"sum of bands including common divisors", A,M)


def centre():
    # The lower endpoint of each prime interval is excluded. Use a finite
    # residue-class population in place of the limiting prime distribution.
    for _ in range(400):
        A = rnd.randint(100,600)
        e = rnd.randint(1,22)
        g = gcd(A,e)
        r = e//g
        lo, hi = sorted(rnd.sample(range(1,38),2))
        for a in range(4,34):
            w = sum(mu(d) for d in divisors(a) if lo<=d<hi)
            actual = sum(w for p in range(1,e+1) if gcd(e,p)==1 and (a*p-A)%e==0)
            ideal = F(w,phi(r)) if a%g==0 and gcd(a//g,r)==1 else F(0)
            check(F(actual,phi(e))==ideal, "unit density for arbitrary left interval",
                  A,e,a,lo,hi)


if __name__ == "__main__":
    vector_mask()
    decomposition()
    boundary()
    centre()
    for label, value in sorted(cnt.items()):
        print(f"{label} = {value:,}")
