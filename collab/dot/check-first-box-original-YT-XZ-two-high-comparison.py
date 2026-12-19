"""Exact enclosing-corner verification for the YT/XZ smooth arms."""
from fractions import Fraction as F
from itertools import product

I=lambda a,b:(F(a),F(b))
x0,y0,z0,t0,C0=I(".14995",".15005"),I(".25995",".26005"),I(".28995",".29005"),I(".29995",".30005"),I(".56240",".56250")
expectU=F("-.011075")
expectM=F("-.006075")
out=[]
for x,y,z,t,C in product(x0,y0,z0,t0,C0):
    N=y+t
    M=x+z
    Hu=max(F(0),C-N)
    Hm=max(F(0),C-M)
    SU=C/2+Hu-x-z/2
    SM=C/2+Hm-y-t/2
    assert Hu<x and Hm<y and max(3*x+Hu,3*y+Hm)<2*C
    assert max(z,t)<C
    # Both-smooth 2D volume and the shortest actual nonzero digit gcd.
    assert max(N+C/2,3*C/2)+Hu/2 < F(".846")
    assert SU<=expectU and SM<=expectM
    assert F(".485000") < F(13,15)*N and F(".381000") < F(13,15)*M
    assert max(N,M) < F(2,3)
    out.append((SU,SM))
assert max(a for a,b in out)==expectU
assert max(b for a,b in out)==expectM
print(len(out),"enclosing corners; smooth U and m squared margins",expectU,expectM)
