from fractions import Fraction as Q
from itertools import product
from math import gcd
from cmath import exp, pi

bounds=[(".25995",".26005"),(".49995",".5"),(".199815",".200060"),("0",".002900")]
rows=[]
for y,p,d,a in product(*(tuple(map(Q,r)) for r in bounds)):
    q=p+a; f=y-d-a; h=2*q+f-1
    assert 0<f<y and 0<h<y
    rows.append(dict(f=f,h=h,nuR=y+p-d,diagonal=2*f+h-y,zero=2*h-q,
      same=3*q+Q(13,4)*f-Q(7,4)-y/2,
      diff=q+f+Q(3,2)*y-1+max(0,Q(1,4)+f/4-y)+max(0,(10*y-27*h)/134,(20*y-67*h)/134)))
assert len(rows)==16
assert min(r["f"] for r in rows)==Q(".056990")
assert min(r["h"] for r in rows)==Q(".059790")
for k,v in dict(f=".060235",h=".063135",nuR=".560235",diagonal="-.079345",
                zero="-.376630",same="-.18426125").items():
    assert max(r[k] for r in rows)==Q(v)
assert max(r["diff"] for r in rows)==Q("-.049740")+Q(".00500875")+Q("1.171955")/134
assert max(r["diff"] for r in rows)<Q("-.035980")
count=0
for p,c0,A in product((2,3,5,7),(4,6,9,15,35),(1,11,13)):
    c=p*c0
    if gcd(A,c)!=1: continue
    units=[x for x in range(c) if gcd(x,c)==1]
    units0=[x for x in range(c0) if gcd(x,c0)==1]
    assert all(sum(x%c0==r for x in units)*len(units0)==len(units) for r in units0)
    for n in range(c):
        value=0j
        for nu in range(0,c,p):
            ram=sum(exp(-2j*pi*nu*x/c) for x in units)/len(units)
            value+=(exp(-2j*pi*nu*A/c)-ram)*exp(2j*pi*nu*n/c)/c
        goal=Q(int((A-n)%c0==0),p)-Q(int(gcd(n,c0)==1),p*len(units0))
        assert abs(value-float(goal))<1e-9
        count+=1
print(len(rows),"exact 16 corners;",count,"centered additive projection rows")
