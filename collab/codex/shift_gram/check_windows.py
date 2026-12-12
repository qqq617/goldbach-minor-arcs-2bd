"""Integer and rational checks for 006. No use of prime densities."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from random import Random
from check_shift import factors, mu, prefix, divisors

rng = Random(0xA19FAC)
counts = Counter()


def check(condition, name, *inputs):
    if not condition:
        raise ArithmeticError((name, inputs))
    counts[name] += 1


def primes(n):
    return [p for p in range(2, n+1) if factors(p) == (p,)]


def short_centre():
    for _ in range(1250):
        U = rng.randint(1, 36)
        Z = rng.randint(U+1, 230)
        g, r = rng.randint(1, 18), rng.randint(1, 22)
        left = sum(F(prefix(a,U), a) for a in range(U+1, Z+1)
                   if a % g == 0 and gcd(a//g, r) == 1)
        total = 0
        for s in divisors(prod(set(factors(g)))):
            for j in range(1, Z//g+1):
                if gcd(j, r) == 1:
                    total += F(mu(s), j*g) * sum(
                        F(mu(v), v) for v in range(1, min(U//s, Z//(g*j))+1)
                        if gcd(v, g*r) == 1
                    )
        check(left == total-int(g == 1), "Mobius with two gcd conditions", g,r,U,Z)
    for A, e, a, p in product(range(2, 76), range(1, 10), range(1, 27), (11,13,17,23)):
        g = gcd(A, e)
        r = e//g
        ok = (a % g == 0 and gcd(a//g, r) == 1 and
              p % r == ((A//g)*pow(a//g, -1, r)) % r)
        check(ok == ((A-a*p) % e == 0), "unit progression including conductor one", A,a,p,e)


def independent_e_windows():
    # Integer proxy for log p and log b. All identities here are coefficientwise.
    big = primes(4100)
    for _ in range(170):
        A = rng.randint(320, 4200)
        U, V = rng.randint(1, 9), 17
        D, B, C = 35, 10, 48
        blo = rng.choice((True, False))
        bs = [b for b in big if B < b <= C and (not blo or A % b)]
        L, R = sorted((rng.randint(U+1, D), rng.randint(U+1, D)))
        lo, hi = sorted((rng.randint(1, A-1), rng.randint(1, A-1)))
        f = Counter()
        for p in big:
            if p <= V:
                continue
            for a in range(L, R+1):
                if lo <= a*p <= hi:
                    f[a*p] += prefix(a,U)*(p % 13+1)
        coeff = Counter()
        for e, b in product(range(1, U+1), bs):
            coeff[e,b] = sum(f[A-b*e*t]*(b % 7+1)
                             for t in range(1, (A-1)//(b*e)+1))
        best, choice = 0, {}
        for e in range(1,U+1):
            v, i, j = max(((sum(coeff[e,b] for b in bs[i:j]),i,j)
                           for i in range(len(bs)+1) for j in range(i,len(bs)+1)),
                          key=lambda item:abs(item[0]))
            best += abs(v)
            choice[e] = ((1 if v >= 0 else -1),bs[i:j])
        dual = sum(weight * sum(sgn*(b%7+1)
                                for e, (sgn,jb) in choice.items()
                                for b in jb if (A-n)%(e*b) == 0)
                   for n,weight in f.items())
        check(dual == best, "absolute per divisor interval supremum", A)
        thresh = rng.randrange(0, U*C+2)
        E = sorted((rng.randint(1,U),rng.randint(1,U)))
        incl = sum(mu(e)*coeff[e,b] for e in range(E[0], E[1]+1)
                   for b in bs if e*b <= thresh)
        direct = sum(weight * sum((b%7+1)*(prefix((A-n)//b, min(E[1],thresh//b))-
                                          prefix((A-n)//b, E[0]-1))
                                   for b in bs if (A-n)%b == 0 and thresh//b >= E[0])
                     for n,weight in f.items())
        check(incl == direct, "joint be cutoff", A,U,E,thresh)
        counts["nonzero absolute per divisor"] += int(best > 0)


def moving_intervals():
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y))

    for m in (1, 2, 3, 4, 7, 12, 15, 16, 17, 30, 33):
        for _ in range(15):
            length = rng.randint(2, 55)
            f = [[0]*length] + [[rng.randrange(-6,7) for _ in range(length)] for _ in range(m)]
            g = [[0]*length] + [[rng.randrange(-9,10) for _ in range(length)] for _ in range(m)]
            endpoints = [[0,0]]+[sorted((rng.randrange(120),rng.randrange(120))) for _ in range(m)]
            cells = sorted(set(v for (lo,hi) in endpoints for v in (lo,hi+1)) | {120})
            labels = [rng.randrange(120) for _ in range(length)]
            rank = [sum(x >= a for a in cells)-1 for x in labels]
            k,t = m.bit_length(),len(cells).bit_length()
            row = max(sum(abs(dot(x,y)) for y in g) for x in g)
            score = 0
            for i,(lo,hi) in enumerate(endpoints):
                r,s = cells.index(lo),cells.index(hi+1)
                check(all((lo <= a <= hi) == (r <= b < s)
                          for a,b in zip(labels,rank)), "compressed rank", i,m)
                score += sum(a*b for a,b,c in zip(f[i],g[i],rank) if r <= c < s)**2
            V = 0
            for l in range(k):
                diffs = [[x-y for x,y in zip(f[min(m,j+2**l)],f[j])]
                         for j in range(0,m,2**l)]
                var = sum(dot(x,x) for x in diffs)
                V = max(var,V)
                for h in range(t):
                    layer = Counter()
                    for j, v in enumerate(diffs):
                        for r, x in zip(rank, v):
                            layer[j,r//2**h] += x*x
                    check(sum(layer.values()) == var, "sum of masses over disjoint rank cells")
            check(score <= 4*k*k*t*t*row*V, "two moving coordinates", m,score)


if __name__ == "__main__":
    short_centre()
    independent_e_windows()
    moving_intervals()
    for key, size in sorted(counts.items()):
        print(f"{key} = {size:,}")
