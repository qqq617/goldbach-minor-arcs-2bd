"""Exact local overlap, one-p CRT/phase, complete zero and scale checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd

pairs=((11,7),(13,7),(17,7),(17,11),(19,13),(19,11),(23,19),
       (23,11),(29,11),(7,11),(7,17))
hits = phases = zero = same = 0
for ell,(u,d),p,V,r,A in product(range(2,10),pairs,(1,5,17),(31,37),(37,41),(1,43,53,67)):
    s = p*V
    if (u-d)%ell or V==r or gcd(u*d*s*r,ell)>1 or gcd(A,u*d*s*r*ell)>1 or gcd(d*s,u*r)>1:
        continue
    g = (u-d)//ell
    c = u*r
    i = pow(d*s,-1,c)
    assert (A*(1+ell*g*s*i))%u==0
    m = A*(1+ell*g*s*i)//u
    B = ell*r*s
    assert (m*u-A)%(ell*s)==(m*d-A)%(ell*r)==0
    x = A*g*pow(d*p,-1,c)%c
    hits += 1
    for h in range(-7,8):
        assert (h*m*u-A*h-h*A*g*i*ell*s)%(u*B)==0
        assert (x*pow(V,-1,c)-A*g*i)%c==0
        phases += 1

for (p,q),(r,s),ell,(u,d),A in product(((3,5),(5,7)),((11,13),(13,17)),(2,4,8),
                                       ((19,23),(19,27),(31,47)),(1,29)):
    if (u-d)%ell or gcd(A*u*d,p*q*r*s*ell)>1:
        continue
    m0 = A*pow(u,-1,ell)%ell
    total = 0
    for z in range(p*q*r*s):
        m = m0+ell*z
        total += (p*((A-m*u)%p==0)-1)*(r*((A-m*u)%r==0)-1)*(
                  q*((A-m*d)%q==0)-1)*(s*((A-m*d)%s==0)-1)
    assert total==0
    zero += 1

    def D(n,b):
        return (b-1)*((A-n)%b==0)-(gcd(n,b)==1)

    total = 0
    for z in range(p*q*r):
        m = m0+ell*z
        total += D(m*u,p)*D(m*d,q)*D(m*u,r)*D(m*d,r)
    assert total==0
    same += 1

corners=[]
for y,d,pi,eta,a in product((F(".25995"),F(".26005")),(F(".199815"),F(".20006")),
                            (F(".49995"),F(".5")),(F(".06245"),F(".0625")),(F(0),F(".00262"))):
    ell,j,r,m = d+a,eta-a,pi-d,1-y
    h = ell+j+2*r-m
    corners.append((y-ell-j,ell-y,j,ell+r+2*j-m,h,r+h-2*y,h/2-r/4,h+j))
want = (F("-.002215"),F("-.057270"),F(".059830"),F("-.114950"),
        F(".122735"),F("-.097080"),F("-.01367875"),F(".185235"))
assert tuple((min if i==2 else max)(r[i] for r in corners) for i in range(8))==want
assert min(r[7] for r in corners)==F(".182070")
assert (hits,phases,zero,same)==(996,14940,52,52)
print(hits,"signed CRT classes;",phases,"finite phases;",zero,"all-distinct zero means;",
      same,"true centered same-V zero means;",len(corners),"exact corners")
