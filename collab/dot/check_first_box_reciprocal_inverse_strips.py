"""Check the exact unit projection and inverse-coordinate mask arithmetic."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def center(x,m):
    return (x+m//2)%m-m//2


def check():
    A,u,g,d,s,t=6,5,1,7,11,13
    Q=d*s*t
    factors=(d,s,t)
    Bs=Counter()
    w={}
    yy={}
    for x in range(Q):
        if gcd(x,Q)!=1:
            continue
        y=A*g*pow(u*x,-1,Q)%Q
        y1,y2=center(y,d*s),center(y,d*t)
        assert (y1-y2)%d==0
        if max(abs(y1),abs(y2))<=16 and abs(y1-y2)<=d:
            Bs[y1%d]+=1
            yy[x]=(y1,y2)
            w[x]=(y1-y2)//d+(x%5)-1
    assert len(set(yy.values()))==len(yy)
    r_tab={r:(r%4)+1 for r in range(-45,46)}
    residues=Counter(r%d for r in r_tab if gcd(r,d)==1)
    from_r=Counter(A*g*pow(u*r,-1,d)%d for r in r_tab if gcd(r,d)==1)
    assert sorted(residues.values())==sorted(from_r.values())
    assert F(sum(Bs.values()),d) <= max(Bs.values())
    proj=0
    counts=Counter()
    for flag in product((0,1),repeat=3):
        D=1
        for p,f in zip(factors,flag):
            if f:
                D*=p
        check_direct=0
        for x,r in product(w,r_tab):
            diff=(x-r)%Q
            same=(diff%(Q//D)==0)
            z=0 if not same else Q//D
            # Exact selection on the n-frequencies in the D-subgroup.
            # e_Q(D k diff) sums to Q/D iff Q/D|diff (geometric series).
            assert z==sum(1 for _ in range(Q//D)) if same else z==0
            if not same:
                continue
            y1,y2=yy[x]
            check_direct+=w[x]*r_tab[r]
            if D%d:
                assert y1%d == A*g*pow(u*r,-1,d)%d
            for p,y in ((s,y1),(t,y2)):
                if D%p:
                    assert (A*g-u*r*y)%p==0 and A*g-u*r*y!=0
            counts[D]+=1
        proj+=F((-1)**sum(flag)*check_direct,D)
    total=0
    for x,r in product(w,r_tab):
        cQ=1
        for p in factors:
            cQ*=p*(int((x-r)%p==0))-1
        total+=w[x]*r_tab[r]*cQ
    assert proj==F(total,Q)
    R=309500
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        h=z+s+q-1000000
        assert R+2*h+285000-3*s<=-290
        assert R+h+137000-2*s<=-840
        assert R+279700-s-z<=-640
    print(len(w),"masked x locations,",sum(counts.values()),"projection matches in",
          len(counts),"divisor patterns; 8 exact corners")


if __name__=="__main__":
    check()

