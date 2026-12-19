"""Exact closed exponents and primitive-product support checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd

rows=0
for y,z,x,t,d,pi,eta,a in product(
    (F(".25995"),F(".26005")), (F(".28995"),F(".29005")),
    (F(".14995"),F(".15005")), (F(".29995"),F(".30005")),
    (F(".199815"),F(".20006")), (F(".49995"),F(".5")),
    (F(".06245"),F(".0625")), (F(0),F(".00262")),
):
    n,m=y+z,x+t
    pp=eta-a
    v=pi-d
    b_v=d+eta
    f_v=d+pp
    b_d=v+eta
    f_d=v+pp
    ev=F("0.5")+(max(b_v,n-f_v)+max(b_v,m-f_v))/2
    ed=F("0.5")+(max(b_d,n-f_d)+max(b_d,m-f_d))/2
    assert ev<=F(".7765075")
    assert ed<=F(".862685")
    assert y-(d+a)>=F(".057270")
    assert pp>=F(".059830")
    assert pp+F(".050")<=F(".112500")
    rows+=1

assert F(".7765075")+F(".215")==F(".9915075")
assert F(".862685")+F(".134")==F(".996685")
assert 2*F(".021")-F(".04361875")==F("-.00161875")
assert 2*F(".021")-F(".050")==F("-.008")
assert F(".021")-F(".059830")==F("-.038830")

crt=0
for p,d in product((13,17,19,23),(1,2,3,4,5,6,7,8,9,10,11,12)):
    q=p*d
    residues=[a for a in range(q) if gcd(a,q)==1]
    image={(a%p,a%d) for a in residues}
    assert len(image)==len(residues)
    assert image==set(product((a for a in range(p) if gcd(a,p)==1),
                              (a for a in range(d) if gcd(a,d)==1)))
    assert max(j for j in range(2,q+1) if q%j==0 and all(j%k for k in range(2,int(j**.5)+1)))==p
    crt+=len(residues)
print(rows,"frame corners;",crt,"combined unit residues and recovered unique large-prime labels")
