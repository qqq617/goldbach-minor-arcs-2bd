"""Independent integer checks on the joint left masks and right sign average."""
from collections import Counter
from itertools import product
from math import gcd
from random import Random
from check_shift import divisors

rng = Random(0x2BD0901)
cnt = Counter()


def check(cond, what, *data):
    if not cond:
        raise ArithmeticError((what, data))
    cnt[what] += 1


def sign_trace():
    # G has target, e and n axes. A missing e may be assigned cell -1.
    for c in range(1, 8):
        for _ in range(7):
            targets, k, width = 4, 9, 6
            weights = [[[rng.randint(-8,8) for _ in range(width)] for _ in range(k)]
                       for _ in range(targets)]
            cell = [[rng.randrange(-1,c) for _ in range(k)] for _ in range(targets)]
            blocks = [[[sum(weights[i][e][n] for e in range(k) if cell[i][e] == j)
                        for n in range(width)] for j in range(c)] for i in range(targets)]
            signs = list(product((-1,1), repeat=c))
            largest = Counter()
            averaged = Counter()
            for w in signs:
                g = [[sum(w[j]*blocks[i][j][n] for j in range(c))
                      for n in range(width)] for i in range(targets)]
                direct = [[sum(w[cell[i][e]]*weights[i][e][n] for e in range(k)
                               if cell[i][e] >= 0) for n in range(width)]
                          for i in range(targets)]
                check(g == direct,"one sign per short divisor")
                for i,j in product(range(targets),repeat=2):
                    pair = sum(x*y for x,y in zip(g[i],g[j]))
                    averaged[i,j] += pair
                    largest[i,j] = max(largest[i,j], abs(pair))
            for i,j in product(range(targets),repeat=2):
                dot = sum(x*y for u,v in zip(blocks[i],blocks[j]) for x,y in zip(u,v))
                check(averaged[i,j] == len(signs)*dot and abs(dot) <= largest[i,j],
                      "direct sum Gram identity", i,j,c)


def rectangles():
    # Prefix of exactly p cells, represented with *zero-based* ranks.
    def layer(p,l):
        return None if (p>>l)%2 == 0 else (p>>l)-1

    for _ in range(70):
        sizes = [rng.randint(1,20) for _ in range(3)]
        limits = [range(c.bit_length()) for c in sizes]
        windows = [[sorted(rng.choices(range(s+1),k=2)) for s in sizes] for _ in range(9)]
        cells = [tuple(rng.randrange(s) for s in sizes) for _ in range(13)]
        count = Counter()
        for levels in product(*limits):
            pointblocks = [tuple(x>>l for x,l in zip(point,levels)) for point in cells]
            for signs in product((0,1),repeat=3):
                sgn = (-1)**(3-sum(signs))
                for e,box in enumerate(windows):
                    block = tuple(layer(ab[s],l) for ab,s,l in zip(box,signs,levels))
                    if None in block:
                        continue
                    for i,key in enumerate(pointblocks):
                        if key == block:
                            count[e,i] += sgn
        for e,box in enumerate(windows):
            for i,point in enumerate(cells):
                inside = all(lo <= x < hi for x,(lo,hi) in zip(point,box))
                check(count[e,i] == int(inside), "three axes and two endpoints",box,point)


def boundary():
    for _ in range(2400):
        A = rng.randrange(17,3000)
        e = rng.randrange(1,55)
        lo = rng.randrange(1,90)
        width = rng.randrange(0,25)
        actual = 0
        for a in range(lo,lo+width+1):
            actual += sum((A-a*p)%e == 0 for p in range(1,(A-1)//a+1))
        # Compute e*lo times the bound, retaining h | A. No prime-number bounds.
        upper = (width+1)*e*lo + A*sum(width+h for h in divisors(gcd(e,A)))
        check(actual*lo*e <= upper, "short left boundary with shared factors", A,e,lo,width)


if __name__ == "__main__":
    sign_trace()
    rectangles()
    boundary()
    for label,size in sorted(cnt.items()):
        print(f"{label} = {size:,}")
