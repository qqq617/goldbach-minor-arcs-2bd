"""Finite CRT, quotient gcd and exact exponent checks for true linear masks."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def powers(n):
    p = 2
    while p*p <= n:
        e = 1
        while n % p == 0:
            n //= p
            e *= p
        if e > 1:
            yield p, e
        p += 1
    if n > 1:
        yield n, n


def root_check():
    nr = n2 = 0
    for d in range(2,210):
        fac = list(powers(d))
        bound = 1
        for p,e in fac:
            bound *= (1 if e == 2 else 2 if e == 4 else 4) if p == 2 else 2
        total = [0]*d
        for x in range(d):
            total[x*x % d] += 1
        local = []
        for p,e in fac:
            tab = [0]*e
            for x in range(e):
                tab[x*x % e] += 1
            local.append((e,tab))
        for t in range(d):
            if gcd(t,d) != 1:
                continue
            m = 1
            for e,tab in local:
                m *= tab[t % e]
            assert total[t] == m <= bound
            nr += 1
            n2 += int(d % 2 == 0)
    return nr,n2


def quotient_check():
    sq = edges = units = 0
    for d0,a in product(range(2,45),range(-44,45)):
        if gcd(d0,a) != 1:
            continue
        for d in (d0,-d0):
            hits = []
            for v,p in product(range(-5,6),(11,13,17,19,23)):
                n = a-d*v
                if not n or gcd(p,d) != 1 or n % p:
                    continue
                m = n//p
                hits.append((v,p,m))
                assert gcd(m,d) == 1
                if m % p == 0:
                    j = m//p
                    assert gcd(j,d) == 1 and p*p % abs(d) == a*pow(j,-1,abs(d)) % abs(d)
                    assert sum(x % abs(d)==p % abs(d) for x in range(p,2*p+1)) <= 1+p//abs(d)
                    sq += 1
            for v,p,m in hits:
                for w,q,n in hits:
                    if p == q:
                        continue
                    assert (v-w) % gcd(m,n) == 0
                    edges += 1
                    if v != w:
                        assert abs(v-w) < q and m % q
                        units += 1
    return sq,edges,units


def left_lock():
    count = 0
    for u in (5,7,11,13,17):
        for d,h,D in product(range(1,u),repeat=3):
            assert sum((d-ell*h*D)%u == 0 for ell in range(1,u//2+1)) <= 1
            count += 1
    return count


def corners():
    rows = []
    mins = []
    graph = []
    ratios = []
    u_mark = []
    for z,s,q,g in product(map(F,('.28995','.29005')),
                           map(F,('.29989','.300185')),
                           map(F,('.5624','.5625')),
                           map(F,('.2895','.29010'))):
        p = q-s
        h = z+s+q-1
        v = s-h
        d = h+2*s-g
        a = 3*s-g
        U = d+a
        base = p/2+U+2*v-z-4*s
        jr = s-g
        ell = 2*v+F('.0027')-F('.032')
        rows.append((base-F('.0162'),base+(z+jr-3*v)/2,base+jr-v,
                     base+(z+ell-4*v)/2,base+ell-2*v))
        mins.append(d-F('.0162')-s)
        w = v+F('.0027')-F('.052')
        l2 = v+w
        l3 = v+2*w
        l4 = v+3*w
        ratios.append((l2-z,l3-z,2*v-z))
        graph.append((base+(z+l2-4*v)/2,base+z+l2-4*v,
                      base+(z+2*l3-7*v)/2,p+U+l4-z-4*s-2*v))
        u_mark.append(U+2*v-z-4*s+F('.0027'))
    m = tuple(max(col) for col in zip(*rows))
    assert m == tuple(map(F,('-.0060225','-.06088','-.1267375','-.0070975','-.0191225'))), m
    assert min(mins) == F('.14583'), min(mins)
    M = tuple(max(col) for col in zip(*graph))
    assert M == tuple(map(F,('-.0170975','-.0442225','-.0172725','-.006615'))), M
    assert max(row[0] for row in ratios) == F('-.04395')
    assert min(row[1] for row in ratios) == F('.0537')
    assert min(row[2] for row in ratios) > 0
    assert max(u_mark) == F('-.11823'), max(u_mark)
    assert max(u_mark)-F('.0027') == F('-.120930')
    return tuple(map(float,m)),float(min(mins)),tuple(map(float,M)),float(max(u_mark))


if __name__=="__main__":
    print("CRT unit roots and even-modulus units:",root_check())
    print("square quotient hits, gcd edges, cross-unit edges:",quotient_check())
    print("unique short left lock checks:",left_lock())
    print("corners, minimum d/S, graph bounds, left-u marked bound:",corners())
