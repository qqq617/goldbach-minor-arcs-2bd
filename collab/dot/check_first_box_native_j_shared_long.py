"""Checks for the true shared long prime in asymmetric J's coefficient table."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,factorial


def coefficients():
    cells=0
    H,B=4,12
    short=range(1,5)
    for prime in (31,37,43,47):
        tab={}
        for e1,e2,a1,a2 in product(short,short,range(-H,H+1),range(-H,H+1)):
            if not a1*a2:
                continue
            J=lcm(e1,e2)
            n0=a1*(J//e1)-a2*(J//e2)
            v,w=prime*e1,prime*e2
            raw=a1*w-a2*v
            assert F(n0,prime*J)==F(raw,v*w)
            if not n0:
                continue
            assert abs(n0)<prime
            h=gcd(n0,prime*J)
            Q,n=(prime*J)//h,n0//h
            assert Q%prime==0 and gcd(n,Q)==1
            for b in range(1,B+1):
                if gcd(b,v*w)>1:
                    continue
                assert (raw%b==0)==(n%b==0)
                if n%b:
                    continue
                k=n//b
                assert k and gcd(k,Q)==1
                key=Q,k,e1,e2,b
                tab[key]=tab.get(key,0)+1
                cells+=1
        assert max(tab.values())<=2*H+1
    return cells


def shift_zeros():
    cells=0
    for p,q,k,l,s,t in product((17,19,23),(17,19,23),range(1,5),range(1,5),
                               range(-5,6),range(-5,6)):
        if p==q:
            continue
        if q*l*s-p*k*t==0:
            assert s==t==0
        cells+=1
    return cells


def constants():
    ds=(2,3,5,7,11,13,17,19,23,29)
    for k in range(len(ds)+1):
        m=1
        for j in ds[:k]:
            m*=j
        assert factorial(k)<=m


def corners():
    axes=((F(".25995"),F(".26005")),(F(".29989"),F(".300185")),
          (F(".06245"),F(".0625")),(F(0),F(".00262")),
          (F(".5624"),F(".5625")))
    vals=[]
    for y,vb,e,a,q in product(*axes):
        S=vb+e
        R=e-a
        V=vb+a
        h=y+S+q-1
        shared=6*F(".00262")+e+h+vb-2*V
        first=h+(R-S-e)/2
        shape=2*(vb+2*F(".00262"))+h-e-V-2*(y+vb)
        vals.append((shared, first+shared/2, shape))
    out=tuple(max(row[i] for row in vals) for i in range(3))
    assert out[0]<=F("-.036435") and out[1] < F("-.014")
    assert out[2]<F("-.68")
    print("shared energy / W first / shape versus C0^2",*(float(x) for x in out))


if __name__=="__main__":
    print("shared coefficient equalities",coefficients())
    print("distinct long-prime zero checks",shift_zeros())
    constants()
    corners()
