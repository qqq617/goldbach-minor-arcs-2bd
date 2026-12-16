from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import isclose
import random


def crt_test():
    count = 0
    for u, r, p in [(5, 7, 11), (11, 13, 17), (13, 19, 17)]:
        c = u * r
        for A in [1, 2, 3]:
            for x, y in product(range(1, u), range(1, r)):
                X = A * (r * pow(r, -1, u) * x + u * pow(u, -1, r) * y) % c
                gh = F((A * x * pow(r * p, -1, u)) % u, u)
                gh += F((A * y * pow(u * p, -1, r)) % r, r)
                assert (gh - F(X * pow(p, -1, c), c)).denominator == 1
                assert (gh + F((X * pow(c, -1, p)) % p, p) - F(X, c*p)).denominator == 1
                for m in [2, 3, 4]:
                    gx, gy = gh - F((A * y * pow(u * p, -1, r)) % r, r), -F((A * y * pow(u * p, -1, r)) % r, r)
                    i, j = int((gx % 1) * m), int((gy % 1) * m)
                    jd = (i-j) % m
                    jd = min(jd, m-jd)
                    dist = min(gh % 1, (-gh) % 1)
                    assert abs(jd - m*dist) <= 1
                count += 1
    return count


def configurations(m, corner_edges, link_edges):
    graph = defaultdict(list)
    for i, j, d in corner_edges + link_edges:
        graph[i].append((j, d))
        graph[j].append((i, -d))
    pieces, coords = 0, {}
    for start in range(8):
        if start in coords:
            continue
        coords[start] = (pieces, 0)
        stack = [(start, None)]
        while stack:
            i, parent = stack.pop()
            for j, d in graph[i]:
                if j == parent:
                    continue
                assert j not in coords  # proper forest, not merely consistency
                coords[j] = (pieces, (coords[i][1] + d) % m)
                stack.append((j, i))
        pieces += 1
    return pieces, coords


def bins_test():
    count = 0
    for m in [2, 3]:
        for corners in permutations("ABCD"):
            for ea, eb, ec in product([0, 1], repeat=3):
                eps = dict(A=ea, B=eb, C=ec, D=1)
                bands = [(2*j, 2*j+1, (13*j+6) % m) for j, label in enumerate(corners)
                         if not eps[label]]
                for breaks in product([0, 1], repeat=4):
                    k = sum(breaks)
                    links = [(2*j+1, (2*j+2) % 8, 0) for j in range(4) if not breaks[j]]
                    pieces, coords = configurations(m, bands, links)
                    assert pieces == 1+k+ea+eb+ec
                    # Directly count configurations with fixed complete blocks;
                    # both B,C lose only one degree if they are banded.
                    j_b, j_c = corners.index("B"), corners.index("C")
                    targets = [Counter(), Counter()]
                    for roots in product(range(m), repeat=pieces):
                        for j, target in [(j_b, targets[0]), (j_c, targets[1])]:
                            d1, s1 = coords[2*j]
                            d2, s2 = coords[2*j+1]
                            target[(roots[d1]+s1) % m, (roots[d2]+s2) % m] += 1
                    assert max(targets[0].values()) == m**(k+ea+ec)
                    assert max(targets[1].values()) == m**(k+ea+eb)
                    assert max(targets[0].values())*max(targets[1].values()) == m**(2*k+2*ea+eb+ec)
                    count += 1
    return count


def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def adj(a):
    return [list(map(complex.conjugate, col)) for col in zip(*a)]

def trace(a):
    return sum(row[i] for i,row in enumerate(a))

def mult(*mats):
    z = mats[0]
    for a in mats[1:]:
        z = mm(z, a)
    return z

def projection_test():
    rng = random.Random(8237)
    count = 0
    for u,r,m in [(3,5,2),(5,7,3)]:
        def ident(n): return [[float(i==j) for j in range(n)] for i in range(n)]
        def proj(n): return [[float(i==j)-1/n for j in range(n)] for i in range(n)]
        def J(n): return [[complex(-1/n) for j in range(n)] for i in range(n)]
        def eye(n): return [[complex(x) for x in row] for row in ident(n)]
        for unbanded in range(4):
            As = []
            for v in range(4):
                entries = [[complex(rng.randint(-2,2), rng.randint(-2,2))
                            if v==unbanded or (i%m-j%m-v)%m==0 else 0j
                            for j in range(r)] for i in range(u)]
                As.append(entries)
            Ap = [mult(proj(u),A,proj(r)) for A in As]
            exact=trace(mult(Ap[0],adj(Ap[1]),Ap[2],adj(Ap[3])))
            expanded=0j
            # Expand the 4 intervening projections, not the matrix entries.
            for b0,b1,b2,b3 in product([0,1],repeat=4):
                Rs = [(J(r) if b0 else eye(r)), (J(r) if b2 else eye(r))]
                Ls = [(J(u) if b1 else eye(u)), (J(u) if b3 else eye(u))]
                expanded += trace(mult(As[0],Rs[0],adj(As[1]),Ls[0],As[2],Rs[1],adj(As[3]),Ls[1]))
            assert abs(exact-expanded) < 1e-8
            count += 1
    return count


def corners_test():
    out = [-F(100)]*4
    for z,s,q in product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),
                         (F('.5624'),F('.5625'))):
        h=z+s+q-1
        got=[z-2*h, z-s/2-h, -s/2, h-s/2-F('.0027')]
        out=[max(a,b) for a,b in zip(out,got)]
    assert out == [F('-.01453'),F('-.012235'),F('-.149945'),F('-.0000575')]
    return tuple(float(x) for x in out)


if __name__ == "__main__":
    print("CRT and bin distance cases:",crt_test())
    print("projection-break and pedestal layouts:",bins_test())
    print("complex matrix projection expansions:",projection_test())
    print("exact endpoint powers:",corners_test())
