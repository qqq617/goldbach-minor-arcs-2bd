"""Finite arithmetic of the restricted inverse-coordinate short blocks."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def centered(x,m):
    return (x+m//2)%m-m//2


def factors(n):
    d=set()
    for v in range(1,isqrt(n)+1):
        if n%v==0:
            d.update((v,-v,n//v,-(n//v)))
    return d


def check():
    A,L,short=6,30,16
    counts=Counter()
    unions=defaultdict(set)
    for u,d,g,s,t in product((5,7),(11,13),(1,2),(19,23,29),(19,23,29)):
        if s==t or (u-d)%g:
            continue
        Q=d*s*t
        J=A*g
        assert gcd(J*u,Q)==1
        both={}
        one={}
        for x in range(Q):
            if gcd(x,Q)!=1:
                continue
            z=J*pow(u*x,-1,Q)%Q
            y1,y2=centered(z,d*s),centered(z,d*t)
            assert y1%d==y2%d
            assert (Fraction(z*t,Q)-Fraction(y1,d*s)).denominator==1
            assert (Fraction(z*s,Q)-Fraction(y2,d*t)).denominator==1
            if abs(y1)<=L:
                one[x]=y1
                if abs(y2)<=L:
                    both[x]=(y1,y2)
        counts["full_x"]+=len(both)
        counts["one_x"]+=len(one)
        assert len(set(both.values()))==len(both)
        for x,(y1,y2) in both.items():
            for delta in range(-short,short+1):
                xp=(x-delta)%Q
                if xp not in both:
                    continue
                Y1,Y2=both[xp]
                Bs=[u*delta*y*Y-J*(Y-y) for y,Y in ((y1,Y1),(y2,Y2))]
                assert Bs[0]%(d*s)==0 and Bs[1]%(d*t)==0
                if not delta:
                    assert x==xp and y1==Y1 and y2==Y2
                    counts["diagonal"]+=1
                    continue
                den=(u*delta*y1-J)%d
                assert den and (Y1+J*y1*pow(den,-1,d))%d==0
                for B,y,Y in zip(Bs,(y1,y2),(Y1,Y2)):
                    if not B:
                        z1=u*delta*y-J
                        assert z1*(u*delta*Y+J)==-J*J and z1 in factors(J*J)
                typ="nonzero" if all(Bs) else ("one_zero" if any(Bs) else "both_zero")
                counts[typ]+=1
                unions[u,d,g,delta,y1,Y1,(y2-y1)//d,(Y2-Y1)//d,typ].add((s,t))
        for x,y in one.items():
            for delta in range(-short,short+1):
                xp=(x-delta)%Q
                if xp not in one:
                    continue
                Y=one[xp]
                B=u*delta*y*Y-J*(Y-y)
                assert B%(d*s)==0
                if delta:
                    den=(u*delta*y-J)%d
                    assert den and (Y+J*y*pow(den,-1,d))%d==0
                counts["one_hat_hits"]+=1
    assert all(counts[z] for z in ("one_zero","both_zero","nonzero"))
    for z0,sg,q in product((289950,290050),(299890,300185),(562400,562500)):
        h=z0+sg+q-1000000
        assert sg-2*h<=-4590
        assert 2*h-z0-sg<=-284765
        assert z0+2*h-2*sg<=-4850
        assert 2*z0+2*h-3*sg<=-14690
        assert Fraction(z0+2*h-2*sg,2)<=-2425
    print(dict(counts), len(unions), "full block patterns, 8 exact corners")


if __name__=="__main__":
    check()

