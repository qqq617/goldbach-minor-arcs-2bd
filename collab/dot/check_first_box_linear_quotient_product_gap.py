"""Integer factor/prime-fibre checks and exact near-product corners."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def pairs(n):
    assert n
    return {(x,n//x) for x in range(-abs(n),abs(n)+1) if x and n%x==0}


def finite():
    ntests = fibres = 0
    pvec = (11,13,17,19)
    S = 11
    for d0,a in product(range(S,46),range(-63,64)):
        if gcd(a,d0)!=1:
            continue
        for d in (-d0,d0):
            hits = {}
            for p,v in product(pvec,range(-9,10)):
                z = a-d*v
                if z and z%p==0:
                    m = z//p
                    assert gcd(m,d)==1
                    hits.setdefault(m,[]).append((p,v))
            for m,coords in hits.items():
                r = a*pow(m,-1,d0) % d0
                assert len(coords) <= 1+S//d0
                assert {(p,(a-p*m)//d) for p in pvec if p%d0==r
                         and abs((a-p*m)//d)<=9} == set(coords)
                fibres += 1
            for n, expected in Counter(x*y for x,y in product(hits,repeat=2)).items():
                assert expected == sum(x in hits and y in hits for x,y in pairs(n))
                ntests += 1
    return ntests,fibres


def corners():
    thick,thin,left = [],[],[]
    for z,s,q,g in product(map(F,('.28995','.29005')),
                           map(F,('.29989','.300185')),
                           map(F,('.5624','.5625')),
                           map(F,('.2895','.29010'))):
        p = q-s
        h = z+s+q-1
        v = s-h
        A0 = 3*s-g
        U = h+2*s-g+A0
        thick.append(p+U+F('.147')-z-4*s)
        thin.append(p+A0+2*v-z-3*s)
        left.append(U+2*v-z-4*s)
    got = tuple(map(max,(thick,thin,left)))
    assert got == tuple(map(F,('-.006815','-.021640','-.120930'))), got
    return tuple(map(float,got))


if __name__ == "__main__":
    print("signed ordered factors, physical p-residue fibres:", finite())
    print("thick, thin, left-unit exact corners:", corners())
