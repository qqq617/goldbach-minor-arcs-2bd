from fractions import Fraction
from itertools import product
from math import gcd
from random import Random

rand=Random(478340)
digit=neutral=0
for _ in range(24000):
    p=rand.choice((5,7,11,13,17,19,23,29))
    a,c=rand.randint(-50,50),rand.randint(-50,50)
    if not a or not c or gcd(a,c)>1: continue
    D=rand.randint(1,10)
    h2,kap=a*D,c*D
    w0,h0=rand.randrange(abs(a)),rand.randint(-30,30)
    Ab=h2*h0-kap*w0
    if Ab%p==0: continue
    i=rand.randint(-20,20)
    shift=rand.choice([k for k in range(-p+1,p) if k])
    j=i+D*shift
    W,J=w0+a*i,h0+c*i
    Wp,Jp=w0+a*j,h0+c*j
    assert Wp-W==h2*shift and Jp-J==kap*shift
    assert J*Wp-Jp*W==Ab*shift
    if gcd(h2,W)==1 and W%p==0:
        assert Wp%p!=0
        neutral+=1
    if J*W*Jp*Wp%p==0: continue
    delta,b=rand.randrange(1,p),rand.randrange(1,p)
    for u in range(p):
        I=int((delta*u*J+b*W)%p==0)
        Ip=int((delta*u*Jp+b*Wp)%p==0)
        assert not (I and Ip)
        assert (I-Fraction(1,p))*(Ip-Fraction(1,p))==Fraction(1,p*p)-Fraction(I+Ip,p)
        digit+=1

centres=(146161,147033,147325,499179,60769,147650)
fg=[a+b+c-pi-e+s for a,b,c,pi,e,s in product(*[(x-5,x+5) for x in centres])]
gmin=min(fg)-1000
assert gmin==27191
cost=Fraction(1000,1000000)-Fraction(gmin,2000000)
assert cost==Fraction(-25191,2000000)
print(f'{digit} digit-centre cases; {neutral} neutral shared-prime cases; all {len(fg)} corners, normalized exponent {cost}')
