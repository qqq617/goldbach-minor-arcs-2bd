"""Finite tests for the two-sided extension and the moving endpoints in 010."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm
from random import Random
from check_shift import mu, prefix

cnt = Counter()
rng = Random(0x0102BD)


def verify(condition, label, *row):
    if not condition:
        raise ArithmeticError((label, row))
    cnt[label] += 1


def integer_extension():
    # Test weights need only agree with 1 on [0,2X]. The two artificial
    # zero points are inside this interval, no matter how X and k are chosen.
    for _ in range(1100):
        X = rng.randint(12, 64)
        A, B = rng.sample(range(X, 2*X+1), 2)
        k = B-A
        b = rng.choice([3,5,7,11])
        e = rng.randint(1,b-1)
        q = rng.randint(1,2*X)
        phi = [rng.randint(-2,2) for _ in range(4*X+1)]
        for n in range(2*X+1):
            phi[n+X] = 1
        def at(n):
            return phi[n+X]**2
        def term(y):
            return b*int(y % (b*e) == 0) - int(y % e == 0)
        def right(a,n,mod):
            return int(a != n and abs(a-n) % mod == 0)
        paired = sum(at(n)*right(B,n,q)*(b*right(A,n,b*e)-right(A,n,e))
                     for n in range(-X,3*X+1))
        extended = sum(at(A-y)*term(y) for y in range(A-3*X,A+X+1) if (y+k)%q==0)
        extra = (b-1)*int(k%q==0) + term(-k)
        verify(extended-paired == extra, "two zero point corrections", X,A,B,b,e,q)
        verify(all((y==0) + (y+k==0) <= 1 for y in (-k,0)), "distinct zero points")
        lo = rng.randint(1,max(1,A//2))
        F0 = {n:rng.randint(-4,5) for n in range(1,2*X+1)}
        lhs = sum(F0[n]*term(A-n) for n in range(lo+1,A-lo))
        rhs = sum(int(lo<n<A-lo)*F0.get(n,0)*phi[n+X]*
                  (b*right(A,n,b*e)-right(A,n,e)) for n in range(-X,3*X+1))
        verify(lhs == rhs, "open interval moved without changes", X,A,lo)


def variation():
    # Direct inclusion of a moving band. To avoid permanently empty central
    # windows at small X, use a nondecreasing artificial edge with slopes 0,1.
    for _ in range(180):
        X = rng.randint(30,260)
        size = rng.randint(2,19)
        samples = sorted(rng.sample(range(X, 2*X+1), size))
        bands = []
        for a in samples:
            edge = a//5
            bands.append(set(range(edge+1,a-edge)))
        outp, inp = set(), set()
        for old, new in zip(bands,bands[1:]):
            out, inc = old-new, new-old
            verify(not outp & out and not inp & inc, "same-edge disjointness")
            outp |= out
            inp |= inc
            for J in (out,inc):
                if not J:
                    continue
                R = rng.randint(1,25)
                verify(len(J)==max(J)-min(J)+1, "consecutive difference segment")
                main = sum((F(mu(a)*mu(b),lcm(a,b)) for a in range(1,R+1)
                            for b in range(1,R+1)), F(0))
                mass = sum(prefix(n,R)**2 for n in J)
                verify(main>=0 and abs(mass-len(J)*main) <= R**2,
                       "local Mobius rounding", R, J)
        verify(len(inp)+len(outp) <= 4*X, "summed moving segments")


def budget():
    eps = F(1,100000)
    eta = F(1,256)
    for u,p,q,r,g in product([F(3,40),F(3,20),F(1,4)],
                              [F(111,256),F(1,2),F(9,16)],
                              [F(1,16),F(9,16)], [0,eps], [0,eta]):
        exponent = (-2+3*r+2*eps+F(7,64)+3*u+p+q+
                    max(0,F(1,4)-u)+max(0,eps+p-q))
        verify(exponent<=-4*eta+6*eps, "smooth spectral margin")
        verify(-2+p+2*q+u+2*r < -2*eta, "smooth Ramanujan margin")
        verify(F(1,2)-F(3,40)+q-1+g+r < -2*eta
               and p+q-1-F(3,20)+r < -2*eta, "smooth diagonal margin")
        verify(F(3,40)+F(1,16)+3*q/2-1+r < -eta and p+q/2-1+r < -eta,
               "smooth free factor margin")
    verify((1-2*F(1,512)) - F(255,256) == 0, "root threshold")


if __name__ == "__main__":
    integer_extension()
    variation()
    budget()
    for label, value in sorted(cnt.items()):
        print(f"{label} = {value:,}")
