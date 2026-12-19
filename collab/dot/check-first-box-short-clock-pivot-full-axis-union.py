from fractions import Fraction as F
from itertools import product
from cmath import exp
from math import gcd, pi

def e(n,m):return exp(2j*pi*(n%m)/m)

center=0
for p in (3,5,7,11,13,17,19):
    for C,n in product(range(1,p),range(p)):
        actual=sum(F(int(n*m%p==C),p)-F(1,p*p) for m in range(p))
        assert actual==-F(int(n==0),p)
        center+=1

prog=agg=inside=0
for a,p2,gp,q,Y,c in product((2,3,5),(7,11),range(-6,7),range(1,28),(1,2,5,12),(1,7,11)):
    if gp==0 or c not in (1,p2):continue
    d=a*gp
    if gcd(d,p2)>1:continue
    ell=q
    common=gcd(d,ell)
    step=abs(d)//common
    got=sum(x!=0 and (ell*c*x)%d==0 for x in range(-Y,Y+1))
    assert got==2*(Y//step)
    if got:assert 1<=Y/step
    prog+=1
    assert gcd(d,p2*q)==gcd(d,q)
    inside+=1
for d,L in product(range(1,60),range(1,90)):
    tau=sum(d%r==0 for r in range(1,d+1))
    assert sum(gcd(d,l) for l in range(1,L+1))<=L*tau
    agg+=1

sdu=phase=0
for p1,p3,p4,ell,bet,c,d,s,f,h,k in product((5,),(7,),(11,),(2,3,13),(-2,1,3),(1,17),(-2,1,3),(-2,1,3),(1,2),(-3,1,2),(-2,2,3)):
    if gcd(ell*bet*c*d*s*f,p1*p3*p4)>1: continue
    hu=p3*h;hv=p3*k;b=ell*c*bet
    left1=b*hu*pow(ell*p3*d,-1,p1)
    left4=-b*hv*pow(ell*p3*s*f,-1,p4)
    assert (left1-b*h*pow(ell*d,-1,p1))%p1==0
    assert (left4+b*k*pow(ell*s*f,-1,p4))%p4==0
    phase+=1
print(f'{center} shifted edge centers; {prog} true beta progressions/{inside} p2-inside identities; {agg} conductor-gcd sums; {phase} intersection phase signs')

ext=[('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),('.49995','.50000'),('.06245','.06250')]

vals=[]
for X,Y,D,p,e in product(*[tuple(map(F,a)) for a in ext]):
 N=X+Y; B=p+e-D; J=1-N-B; U=B+J; L=N+J; FF=N-B
 vals.append((F('.004')+L-D-F('.5'),F('.004')+(U+L)/2-D-F('.5'),
              F('.004')+2*D+L-1-FF, F('.004')+2*D-N+F('.005'),F('.008')+F('1.5')*L-1))
got=tuple(map(max,zip(*vals)))
assert got==tuple(map(F,('-.058400','-.0820575','-.005780','-.000780','-.035510')))
print(f'{len(vals)} corners: {list(map(float,got))}')
