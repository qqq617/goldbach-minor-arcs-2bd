#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as F
from math import gcd
r=0
for p0,p1,p2 in product((11,13),(17,19),(23,29)):
    Pp=p1*p2;P=p0*Pp
    seen=set()
    for theta in range(1,P):
        if gcd(theta,P)>1:continue
        c0=theta*pow(Pp,-1,p0)%p0
        c1=theta*pow(p0,-1,Pp)%Pp
        assert (c0*Pp+c1*p0-theta)%P==0
        assert (c0,c1) not in seen
        seen.add((c0,c1));r+=1
h=0
for n,m in product(range(-25,26),repeat=2):
    if not n or not m:continue
    g=gcd(n,m);u,v=n//g,m//g
    actual=sum(1 for a,b in product(range(-9,10),repeat=2) if a and b and n*b==m*a)
    assert actual==2*(9//max(abs(u),abs(v)))
    h+=1
S,X,L,E,eta=map(F,(55,700,11,550,5))
# normalized output scales before the outer square root
p1=(X/S**3)**2*(S**4/X)*S**4*S**3/(S*X*L**3)**2
assert p1==S**3/(X*L**6)
sig,k,B=F('.300185'),F('.152735'),F('.2899')
assert sig/4+3*k/4-3*B/4==F('-.0278275')
assert (sig-B)/2-F('.0430')/4==F('-.0056075')
print(r,h,'finite clock injectivity and signed ratio-height checks')
