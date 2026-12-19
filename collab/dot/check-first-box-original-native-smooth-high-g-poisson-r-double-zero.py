"""Exact local right-zero root sums, complete b-unit classes, and corners."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import gcd, pi

def e(m,x):
    return exp(2j*pi*(x%m)/m)
count=0
for u,t,s,b,B in product((13,17),(5,7,11),(2,3,13),range(-7,8),range(-13,14)):
    if gcd(u*s*b,t)!=1:
        continue
    acc=0j
    for l,z in product(range(1,t),repeat=2):
        val=(u-z)*(b+B*pow(u*z,-1,t))
        acc+=e(t,pow(s*l,-1,t)*val)
    exact=1+t*int(B%t!=0 and (b*u*u+B)%t!=0)
    assert abs(acc-exact)<1e-7
    count+=1

progressions=0
for p,R in ((5,7),(5,11),(7,11)):
    r=p*R
    ws={-2:.5,-1:.7,1:.3,2:.9}
    vals=[sum(ws[g]*e(r,-b*g) for g in ws) for b in range(r)]
    assert abs(sum(vals[b] for b in range(r) if gcd(b,r)==1)-sum(ws.values()))<1e-7
    for t,s in ((p,R),(R,p)):
        for x in range(1,t):
            u=sum(vals[b] for b in range(r) if b%t==x and gcd(b,r)==1)
            pred=-sum(ws[g]*e(t,-x*pow(s,-1,t)*g) for g in ws)
            assert abs(u-pred)<1e-7
            progressions+=1

C=tuple(product(*(tuple(map(F,p)) for p in (
 (".259950",".260050"),(".199815",".200060"),("0",".002620"),
 (".499950",".500000"),(".499950",".500000"),
 (".062450",".062500"),(".062450",".062500")
))))
data=[]
for n,d,j,pi,po,ei,eo in C:
    P=d+j; J=eo-j; R=po-d; I=ei-j+pi-d; S=J+R
    f=n-P; H=P+I+S+n-1
    assert f<min(J,R) and H<n
    data.append((f+2*H-n/2-S,H-S))
assert tuple(max(x[i] for x in data) for i in range(2))==tuple(map(F,("-.062005","-.177450")))
print(count,"local complete sums,",progressions,"unit b classes,",len(C),"rational corners")
