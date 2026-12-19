"""Exact packet algebra and endpoint arithmetic for unselected dual collisions."""
from itertools import product
from math import gcd
from fractions import Fraction as F


def check():
    counts=dict(active_lifts=0, unit_carriers=0, proper_partitions=0)
    P0=(3,5,7); P=105; d=11; V=13
    parts=(((0,1),(2,)),((0,2),(1,)),((0,),(1,2)),((0,1,2),))
    for part, flags, digits in product(parts, product((0,1),repeat=3), product((-2,-1,1,2),repeat=3)):
        A={p for p,f in zip(P0,flags) if f}
        m=s=1
        for p in P0:
            if p in A: m*=p
            else: s*=p
        dat=[]
        for block,j in zip(part,digits):
            pi=mi=si=1
            for ix in block:
                p=P0[ix]; pi*=p
                if p in A: mi*=p
                else: si*=p
            dat.append((pi,mi,si,j))
        R=sum((P//pi)*j for pi,mi,si,j in dat)
        Rm=sum((P//pi)*j for pi,mi,si,j in dat if mi>1)
        assert (R-Rm)%m==0
        assert F(Rm,m)==sum(F((s//si)*j,mi) for pi,mi,si,j in dat if mi>1)
        counts["active_lifts"]+=1
        if 0<len(A)<3:
            assert sum(mi>1 and si==1 for pi,mi,si,j in dat)<=1
            counts["proper_partitions"]+=1
        for pi,mi,si,j in dat:
            if mi==1:
                continue
            for e in range(1,s+1):
                if s%e: continue
                C=d*V*e
                for va,vs in product(range(1,mi+1),range(1,si+1)):
                    if mi%va or si%vs: continue
                    mp=mi//va; up=(s//si)*vs
                    assert gcd(mp,C)==1 and gcd(up,d)==1
                    assert (F(j*va*vs,pi)==F(j*vs,mp*si))
                    assert (-3*up)%d != 0
                    counts["unit_carriers"]+=1
    Smin=F(".299890"); Smax=F(".300185"); Lmin=F(".147450")
    Emin=F(".584390"); Xmax=F(".468605")
    rr=( -Lmin+max(0,2*Smax-Emin), -3*Lmin/2+max(0,2*Smax-Emin)/2,
          -Lmin, 2*Smax-Emin-2*Lmin, -2*Lmin, Xmax-Smin-2*Lmin)
    assert max(rr)==F("-.131470")
    assert F(".01229625")+max(rr)/2 < F("-.0054")
    return counts, rr


if __name__=="__main__":
    print(check())
