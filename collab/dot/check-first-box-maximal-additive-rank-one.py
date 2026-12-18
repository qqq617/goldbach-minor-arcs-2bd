from fractions import Fraction as F
from itertools import product
from math import gcd

tests=[0,0]; opposite=[0,0]
# Exact toy unit-return record; t and y2 may be chosen by enforcing
# the returned congruence with the same D1 modulo v0.
for v,p,a,b,s,t,A,g,pX in [
        (451,17,2,3,13,19,2,2,23),(437,13,2,3,17,29,2,2,11),
        (647,13,2,3,17,19,4,2,23),(919,17,2,3,19,23,2,2,29)]:
    C=v*p
    if gcd(A*g*a*b*s*t*pX,C)>1: continue
    c0lift=v*(1+pX*s//v)
    for c0 in (v,c0lift):
        if gcd(c0,p*g*a*b*s*t*pX)>1 or c0<=pX*s: continue
        C=c0*p;ks=(c0-pX*s)//g
        if ks*g!=c0-pX*s: continue
        for e in range(1,c0+1):
            if c0%e: continue
            v0=c0//e
            for branch in (0,1):
                ell=e*(p if branch else 1)
                for z0 in range(1,min(C,200)):
                    if gcd(z0,C)>1: continue
                    star=p*pow(p,-1,c0)*z0%C
                    D1=star%(C//ell)+C//ell
                    assert D1>0 and D1%v0==z0%v0
                    if branch==0: assert D1%p==0
                    y1=(-A*g*a*pow(pX*s*z0,-1,C))%C
                    R=(ks*D1*y1-a*A)
                    assert R%v0==0 and R+a*A!=0
                    mp=R//v0
                    assert v0*mp+a*A==ks*D1*y1
                    if ks%a==0: assert mp%a==0
                    y2=(-A*g*b*pow(pX*t*z0,-1,C))%C
                    B=b*s*y1-a*t*y2
                    assert B%C==0
                    xi=B//C
                    K=b*s*y1-C*xi
                    assert K==a*t*y2 and K!=0
                    tests[branch]+=1
                    opposite[branch]+=int(xi!=0)
C=[]
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),('.25995','.26005'),
                                           ('.199815','.20006'),('.5624','.5625')]]):
    nu=x+y; f=nu+d-q
    C.append(F('.018')+f-d)
assert max(C)==F('-.134300')
assert min(tests)>0 and min(opposite)>0
print(tests,opposite,'first returns and noncollinear opposing divisor locks by p|ell case')
print(len(C),'exact corners',max(C))
