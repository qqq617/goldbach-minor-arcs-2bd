"""Integer and exact-rational cross-checks for notes 007, 008 and 009."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, prod

PRIMES = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61)


def odd_terms(ct):
    counts = Counter()
    for k in range(1, 7):
        for ps in combinations(PRIMES, k):
            v = prod(ps)
            mob = sum((-1)**j for j in range(k + 1)
                      for pp in combinations(ps, j) if prod(pp)**2 <= v)
            if k == 1:
                expected = 1
            elif ps[-1]**2 > v or k % 2 == 0:
                expected = 0
            elif k == 3:
                expected = -2
            else:
                large = [set(pair) for pair in combinations(ps, 2) if prod(pair)**2 > v]
                assert all(a & b for a, b in combinations(large, 2))
                l = len(large)
                counts[l] += 1
                expected = 6 - 2*l
            assert expected == mob
            ct["007 squarefree cutoffs"] += 1
    assert set(counts) == set(range(5))


def multiply_local(terms, b):
    out = Counter()
    for a, mult in terms.items():
        for i in range(min(a, b)+1):
            out[a+b-2*i] += mult
    return out


def level_primes(ct):
    missed = 0
    for v in product(range(5), repeat=3):
        tot = sum(v)
        mult = Counter({0: 1})
        for b in v:
            mult = multiply_local(mult, b)
        rev = Counter({0: 1})
        for b in reversed(v):
            rev = multiply_local(rev, b)
        assert mult == rev
        for j in mult:
            assert 0 <= j <= tot and (tot-j) % 2 == 0
            if tot:
                assert -tot-j < 0 and 3-2*tot-j <= 0
                if not j:
                    missed += 1
            ct["008 bad-prime triple outputs"] += 1
    assert missed and 0 in multiply_local(Counter({1: 1}), 1)

    theta = Q(7,64)
    worst = [-1,-1]
    for n in (Q(127,1000),Q(2,15),Q(167,1250)):
        main = 2*theta/3
        assert theta-n <= main
        assert theta-n/2 <= main
        assert 2*theta-2*n <= main
        assert 2*theta-(2-2*theta)*n <= main
        for j in (3,4):
            exp = (j-4)*n + main + Q(2,3)*max(0, Q(1,2)-j*n)
            exp += max(Q(0),(6-j)*n*Q(3,2)-j*n) / 3
            assert exp == (main if j == 4 else Q(13,32)-Q(5,2)*n)
            term = -1+6*n+Q(1,8)+exp
            worst[4-j] = max(worst[4-j],term)
            ct["008 level bounds"] += 1
    assert worst == [-Q(29,60000),-Q(23,20000)]


def phase(ct):
    shifts = (2, 14, 22, 154, 230)
    for c0, d, s in product((11*17,13*19,17*19),(13,11,23),(7,11,13)):
        if gcd(c0,d*s) > 1:
            continue
        diff = c0 - d*s
        for l in range(1, abs(diff)+1):
            if diff % l:
                continue
            for r1, r2, delta in product(range(1,7), range(1,7), (1,2,3)):
                if gcd(c0*r2, d*s*r1) != 1 or diff % (l*delta):
                    continue
                f = diff//(l*delta)
                j = delta*l
                L = j*r1*r2
                x1, x2 = pow(c0,-1,j*r1), pow(d*s,-1,j*r2)
                assert (x2-x1) % j == 0
                x = x1 + j*r1*((x2-x1)//j*pow(r1,-1,r2) % r2)
                for A in shifts:
                    if gcd(A,c0*d*s*r1*r2*delta) != 1:
                        continue
                    t = gcd(l,A)
                    assert (s - c0*pow(d,-1,delta*abs(f)*t)) % (delta*abs(f)*t) == 0
                    for h in (-2,1,3):
                        lhs = Q(A*h*x,L)
                        rhs = Q(A*h,c0*L)+Q(A*f*h*pow(d*s*r1,-1,c0*r2), c0*r2)
                        assert (lhs-rhs).denominator == 1
                        ct["009 CRT phases"] += 1

def second_square(ct):
    for c, d, f, A in product((37,49,51,77),(2,5),(1,2,3,4,5,6),(10,14)):
        if gcd(c,d) != 1:
            continue
        for inside in (False,True):
            groups = {}
            for s,r,h in product((7,11,13,17,19,23),range(1,6) if inside else (1,),(-3,-1,1,2,3)):
                if gcd(s*r,c*A) != 1:
                    continue
                y = s*r
                pos = (A*f*h*pow(d*y,-1,c)) % c
                groups.setdefault(s % f, []).append((y,h,pos))
            for seq in groups.values():
                for (y,h,z),(a,b,w) in product(seq,repeat=2):
                    freq = h*a-b*y
                    assert (z-w-A*f*freq*pow(d*y*a,-1,c)) % c == 0
                    ct["009 expanded inner phases"] += 1

    for n in (4,6):
        if n == 4:
            top, s0, s1 = Q(504,1000),Q(248,1000),Q(252,1000)
            expected = [-Q(15025,100000),-Q(4459375,10**8),-Q(8125,10**7)]
        else:
            top, s0, s1 = Q(510,1000),Q(1635,10000),Q(17,100)
            expected = [-Q(14125,100000),-Q(459375,10**8),-Q(153125,10**7)]
        worst = [-1]*3
        for u, s, p, e in product((Q(1,2),top),(s0,s1),
                                   (Q(111,256),Q(1,2)),(Q(0),Q(1,16))):
            T = s+e if n == 6 else s
            F = u-p
            H = p+2*e+u-1
            D = u+e-T
            lam = Q(7,128)+max(Q(0),Q(1,2)-2*T)/4
            exp = [e+(u+e)/2-(1-u),2*F+H-T,lam+F+H+T/2-D]
            assert exp[2] == lam+u+e+Q(3,2)*T-1
            worst = list(map(max, worst, exp))
            ct["009 box endpoints"] += 1
        assert worst == expected, (worst, expected)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    counts = Counter()
    for check in (odd_terms, level_primes, phase, second_square):
        check(counts)
    for name, count in counts.items():
        assert count > 0
        print(name, count)
