"""Exact CRT-prime pole noncancellation and first-box shared-t corner scales."""
from fractions import Fraction as F
from itertools import product
from collections import Counter


def poles():
    count=0
    for p in (5,7,11,13,19):
        for depth in (1,2,3,4):
            for shifts in product(range(1,p),repeat=depth):
                finite=Counter({0:1})
                for u in shifts:
                    updated=Counter(finite)
                    for x,c in finite.items():
                        updated[(x+u)%p]-=c
                    finite=updated
                assert any(c%p for c in finite.values())
                count+=1
    return count


def corners():
    r=F(".303")
    out=[]
    for z,s,q in product(map(F,(".28995",".29005")),
                         map(F,(".29989",".300185")),
                         map(F,(".5624",".5625"))):
        h=z+s+q-1
        ell=z+r-h
        assert ell-s>0 and ell-z>0
        assert ell-s<z and ell-z<s
        assert ell-s< s
        assert ell-z< z                # all differencing lengths smaller than residual primes
        assert z+r-h-s<z               # same s, different d: only zero or all local units
        assert r-h<z                   # same d, different s
        gain=max(-(ell-s)/2,-(ell-s)/4,-(ell-z)/8,((z+s)/2-ell)/8)
        raw=3*h/2+(z+r)/2-s/4
        out.append((gain,raw+gain/2,raw,raw-s/4,3*h/2+r/2-(z+s)/4,h+(z+r-s)/2,(3*h+s-z)/2))
    bounds=tuple(max(x) for x in zip(*out))
    want=tuple(map(F,("-.0181496875",".44150640625",".45058125",".375535",".23304375",".2991675",".23417")))
    assert bounds==want
    return tuple(map(float,bounds))


if __name__=="__main__":
    print(poles(),"nonvanishing finite-difference pole patterns")
    print(corners(),"dual saving and normalized corner maxima")
