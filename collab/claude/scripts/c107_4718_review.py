#!/usr/bin/env python3
# Claude 107: finite checks behind the review of the 47.18 closure.
# Reads nothing; pure arithmetic.  Run: python3 -B collab/claude/scripts/c107_4718_review.py
import random
from fractions import Fraction as Fr
from itertools import product, combinations
from math import gcd

U6 = Fr(1, 10**6)


def md(a, m):
    return a - m * (a // m)


def reciprocity_476():
    # 476 sec 2: the m-Poisson phase m0/K equals A/(uK) + A g inv(ds)/(ur) mod 1
    random.seed(1)
    n = bad = 0
    while n < 3000:
        l, de = random.randint(1, 30), random.randint(1, 6)
        s, r = random.randint(1, 40), random.randint(1, 40)
        g, d = random.randint(1, 20), random.randint(1, 400)
        u = d + l * de * g
        A = random.randrange(2, 10**6, 2)
        if gcd(s, r) != 1 or gcd(u, d) != 1 or gcd(u * r, d * s) != 1:
            continue
        if gcd(A, l * de * s * r * u * d) != 1:
            continue
        K = l * de * s * r
        sols = [m for m in range(K)
                if md(m * u - A, l * de * s) == 0 and md(m * d - A, l * de * r) == 0]
        n += 1
        if len(sols) != 1:
            bad += 1
            continue
        val = Fr(sols[0], K) - Fr(A, u * K) - Fr(A * g * pow(d * s, -1, u * r), u * r)
        bad += int(val.denominator != 1)
    print(f'476 sec 2 phase identity: {n} random cases, {bad} failures')


def t_star_445(x, y, z, pi, eta):
    w = 1 - x - y - z
    ivs = [(Fr(0), Fr(7, 100))]
    for a in (x, y, z, w):
        for r in (Fr(0), eta):
            T = a + r
            if T > Fr(30, 100):
                continue
            zz = max(Fr(0), Fr(1, 2) - 2 * T)
            lo = max(Fr(0), 4 * T + eta + 2 * pi + zz - Fr(19998, 10**4))
            hi = min(T - eta - Fr(2, 10**4), Fr(9998, 10**4) - 3 * T - eta - zz, pi / 3)
            if lo <= hi:
                ivs.append((lo, hi))
    ivs.sort()
    t = Fr(0)
    for a, b in ivs:
        if a > t:
            break
        t = max(t, b)
    return t


C4718 = dict(x=186136, y=267076, z=273256, w=273532, p=498426, e=61750)


def t_star_4718():
    ok = True
    for sg in product((-101, 101), repeat=5):
        v = [Fr(C4718[k] + s) * U6 for k, s in zip('xyzpe', sg)]
        ok = ok and t_star_445(*v) == v[3] / 3
    print(f'47.18: 445 t* equals pi/3 at all 32 corners (radius 101e-6): {ok}')


def i_sec6():
    # I sec 6 margins at 31.18 and 47.20 sample centres, j at both ends of [j-, j+]
    pts = {'31.18': (224441, 225708, 232719, 317132, 495896, 61750),
           '47.20': (221976, 224603, 228222, 325200, 494399, 61438)}
    for k, v in pts.items():
        x, y, z, w, p, e = [Fr(c) * U6 for c in v]
        jm, jp = z - e - Fr(15, 10**5), p - w + Fr(15, 10**5)
        rows = []
        for j in (jm, jp):
            yy, f = p - j, x - j
            h = 2 * (p + e) + f - 1
            rows.append((f, Fr(1336, 10**4) - f, 2 - 3 * (x + e + yy), yy - f - e,
                         yy - h - e, yy + e - 2 * h, 2 * x + 2 * e - 3 * h))
        mins = ', '.join(format(float(min(c)), '.6f') for c in zip(*rows))
        print(f'I sec 6 {k}: j in [{float(jm):.6f}, {float(jp):.6f}], minima {mins}')


def crit1(u, l, q):
    return min(l - max(2 * u + 3 * q - 2, u / 3 + 2 * q - 1), u - l)


def crit2(nu, s, l, q):
    f = nu - l
    h = 2 * q + f - 1
    return min(f - Fr(15, 10**5), s - 2 * f - h - Fr(2, 10**4),
               Fr(7498, 10**4) - (q + 5 * f / 4 + s / 2),
               Fr(9998, 10**4) - (q + f + 3 * s / 2))


def t34_rows():
    # complementary-coverage sec 3 table rows for 47.18, all 2^7 vertices of the 7D box
    def verts(dlo, dhi):
        for sg in product((-101, 101), repeat=6):
            v = {k: Fr(C4718[k] + s) * U6 for k, s in zip('xyzwpe', sg)}
            for d in (dlo, dhi):
                v2 = dict(v)
                v2['d'] = Fr(d) * U6
                yield v2
    Q = lambda v: v['p'] + v['e']
    rows = [('e divisor 3600-34000, (2) YZ mark Y, l=bJ', 3600, 34000,
             lambda v: crit2(v['y'] + v['z'], v['y'], v['p'] + v['d'], Q(v))),
            ('14200-30000, (2) ZW mark Z, l=Ve', 14200, 30000,
             lambda v: crit2(v['z'] + v['w'], v['z'], v['p'] - v['d'] + v['e'], Q(v))),
            ('30000-55000, (2) YZ mark Y, l=Ve', 30000, 55000,
             lambda v: crit2(v['y'] + v['z'], v['y'], v['p'] - v['d'] + v['e'], Q(v))),
            ('55000-83300, (2) XY mark Y, l=V', 55000, 83300,
             lambda v: crit2(v['x'] + v['y'], v['y'], v['p'] - v['d'], Q(v))),
            ('101700-118000, (2) XW mark W, l=Ve', 101700, 118000,
             lambda v: crit2(v['x'] + v['w'], v['w'], v['p'] - v['d'] + v['e'], Q(v))),
            ('118000-145000, (2) XY mark Y, l=Ve', 118000, 145000,
             lambda v: crit2(v['x'] + v['y'], v['y'], v['p'] - v['d'] + v['e'], Q(v))),
            ('154000-185000, (1) U=Y, l=De', 154000, 185000,
             lambda v: crit1(v['y'], v['d'] + v['e'], Q(v))),
            ('185000-211500, (1) U=W, l=De', 185000, 211500,
             lambda v: crit1(v['w'], v['d'] + v['e'], Q(v))),
            ('215500-250000, (1) U=Y, l=D', 215500, 250000,
             lambda v: crit1(v['y'], v['d'], Q(v)))]
    for name, lo, hi, fn in rows:
        m = min(fn(v) for v in verts(lo, hi))
        print(f'    {name:44s} min margin {float(m):+.6f}')


def t34_combinatorics():
    # surviving b: every sub-product of exponent <= .25 lies in bands 0-3;
    # a prime above .25 has complement in [kappa, .25], hence in band 3
    bands = [(5000, 14200), (83300, 101700), (145000, 154000), (211500, 215500)]
    B = [(Fr(a) * U6, Fr(b) * U6) for a, b in bands]
    pmin, pmax = Fr(498325) * U6, Fr(498527) * U6
    half = Fr(1, 4)
    big = (pmin - B[3][1], pmax - B[3][0])
    labels = B + [big]

    def ok_small(lo, hi):
        return lo > half or hi > half or any(not (hi < a or lo > b) for a, b in B)
    surv = []
    # 3 primes of band 0 or 2 of band 1 already fail; 4 of band 2, 3 of band 3, 2 big exceed pi
    for cnt in product(range(4), range(3), range(4), range(3), range(2)):
        ms = [i for i, c in enumerate(cnt) for _ in range(c)]
        if len(ms) < 2:
            continue
        lo = sum(labels[i][0] for i in ms)
        hi = sum(labels[i][1] for i in ms)
        if hi < pmin or lo > pmax:
            continue
        good = True
        for k in range(1, len(ms)):
            for T in set(combinations(ms, k)):
                tlo = sum(labels[i][0] for i in T)
                thi = sum(labels[i][1] for i in T)
                rlo, rhi = max(tlo, pmin - (hi - thi)), min(thi, pmax - (lo - tlo))
                if rlo > rhi or not ok_small(rlo, rhi):
                    good = False
                    break
            if not good:
                break
        if good:
            surv.append(cnt)
    print(f'47.18 surviving band multisets (bands 0,1,2,3,big): {surv}')


if __name__ == '__main__':
    reciprocity_476()
    t_star_4718()
    i_sec6()
    print('47.18 T34 reduction rows, criteria (1)=528(1) and (2)=417(2):')
    t34_rows()
    t34_combinatorics()
