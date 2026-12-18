#!/usr/bin/env python3
"""Exact corner audit of the original low-product eta-diagonal dyads."""
from fractions import Fraction as F
from itertools import product

def run():
    R=lambda z:F(z,1000000)
    rows=[]
    for b in product((149950,150050),(259950,260050),(199815,200060),
                     (499950,500000),(62450,62500)):
        x,y,d,pi,eta=map(R,b)
        a=R(18000)
        n=x+y
        c=n+d
        q=pi+eta
        f,h=c-q,c+q-1
        V=pi-d
        Lk,Ln=V+3*d-n,h+2*d-eta
        theta=F(7,64)
        base=(a+eta)/2+h+d+(V+f)/2-3*n/2
        assert 2*d<Lk and 2*d<Ln and Lk+Ln-4*d>=R(81000)
        assert Lk+Ln-4*d==2*pi+d-1
        smallK=base+(2*d-Lk)*(F(1,2)-theta)+(f-a)*theta+(Ln-2*d)/2
        smallY=base+(eta-h)/2+theta*(2*d-eta)+(Lk-2*d)/2
        prod=base+(Lk+Ln-4*d)/2-(1-theta)*R(81000)
        rows.append((smallK,smallY,prod))
    out=tuple(max(t) for t in zip(*rows))
    assert out==tuple(map(F,("-0.005173125","-0.0013828125","-0.000490625")))
    return len(rows),tuple(float(t) for t in out)

if __name__=="__main__":
    print("32 correlated corners (small K, small Y, low product):",run())
