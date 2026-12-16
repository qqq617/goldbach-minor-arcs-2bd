"""Exact indexing, singular v branch, additive-denominator classification and corners."""
from itertools import product
from fractions import Fraction as F
from math import gcd

seen=zero=short=0
for u,P,V,x,v in product((19,23),(3,5),(11,13),(1,5,7),(11,13,17)):
    r=P*V
    c=u*r
    for z in range(r):
        if gcd(v,c)==1:
            point=(x+u*z)*pow(v,-1,c)%c
            for k in range(-11,12):
                M=z+r*k
                if (x+u*M)%v==0:
                    m=(x+u*M)//v
                    assert (m-point)%c==0
                    seen+=1
        elif v==V:
            for k in range(-3,4):
                assert ((x+u*(z+k*r))%v==0)==(z%v==(-x*pow(u,-1,v))%v)
                zero+=1
    for b in range(1,r):
        d=r//gcd(b,r)
        assert d in (P,V,r)
        if d==P:
            a=b//gcd(b,r)
            for j in range(-4,5):
                assert abs(F(j,v)-F(a,d))>=F(1,v*d)
                short+=1
print("CRT peaks",seen,"artificial lock",zero,"small-denominator offsets",short)

rows=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in [
    (".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
    (".211499",".215501"),("0",".001965")]]):
    rho=eta-j; sig=pi+eta-d-j; h=y+sig+pi+eta-1; v=pi-d
    rows.append((sig-v-h,sig-v-h+rho,h-v,h-sig))
z=[max(r[i] for r in rows) for i in range(4)]
print("normal cap, short cap, H/V, H/S",z,[float(a) for a in z])
assert z[:3]==[F("-.109773"),F("-.048124"),F("-.110594")]
assert z[3]<0

