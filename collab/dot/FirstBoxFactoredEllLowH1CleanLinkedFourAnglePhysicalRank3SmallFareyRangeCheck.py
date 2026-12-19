"""Exact phase and scale anchors for the smaller Farey range annex."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
n=0
for f in (1,2,6,9,10,15):
    for ts in ((2,3,4,5),(3,3,6,9),(2,4,6,8)):
        D=f*lcm(*ts)
        for d in (11,13,17,19,23,29):
            if gcd(d,D)!=1:
                continue
            for vs in ((1,2,-1,3),(2,3,4,5),(1,-1,-2,2)):
                rs=sum(u*(D//(f*t)) for t,u in zip(ts,vs))
                for x in (-5,-1,1,7):
                    r=sum(F(101*u*x*pow(d,-1,f*t),f*t) for t,u in zip(ts,vs))
                    assert (r-F(101*rs*x*pow(d,-1,D),D)).denominator==1
                    n+=1
assert n==1296
assert 4*F('.290050')==F('1.160200')
assert 4*F('.299890')==F('1.199560')
assert 2*F('.027835')-F('.450925')/2==F('-.1697925')
args=list(product((F('.299890'),F('.300185')),
                  (F('.289950'),F('.290050')),
                  (F('.562400'),F('.562500')),
                  (F('.289900'),F('.290300'))))
a=max(F('.134')/2+F(19,16)*s-F(5,4)*b-(2*z+s-q)/4+F('.0054')/4 for s,z,q,b in args)
c=max(F('.134')/2+F(13,16)*s-F(7,8)*b-(2*z+s-q)/4 for s,z,q,b in args)
assert a==F('-.016951562500') and c==F('-.022158437500')
assert max(a,c)<F('-.0054')
print(n,a,c)
