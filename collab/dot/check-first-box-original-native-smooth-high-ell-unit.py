"""Exact corners for the new p'-class restriction."""
from fractions import Fraction as F
from itertools import product

co=((".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),(".062450",".062500"),
    (".062450",".062500"))
C=tuple(product(*(tuple(map(F,p)) for p in co)))
out=[]
for n,d,a,pi,po,ei,eo in C:
    P=d+a; J=eo-a; I=ei-a+pi-d; S=J+po-d; H=P+I+S+n-1; K=H+I
    assert P>J and H>J and n-P+n<n+S
    out.append((H+S/2-I-J/2,H+K/2-n-S/2-J/2))
assert tuple(max(u[j] for u in out) for j in range(2))==tuple(map(F,("-.0273575","-.0134475")))
print(len(C),"closed-frame checks")
