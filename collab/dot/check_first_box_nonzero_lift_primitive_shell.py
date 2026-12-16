from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from cmath import exp, pi

def ft(x): return exp(2j*pi*float(x%1))
def inv(a,p): return pow(a,-1,p)
P=(3,5,7,11); M=prod(P[:3]); outside=P[3]
sub=[(prod(p for p,b in zip(P,bits) if b),(-1)**sum(bits))
     for bits in product((0,1),repeat=4)]
for K,X,L in product(range(-13,14),range(-15,16),product(range(-1,2),repeat=3)):
    got=F(0)
    for t,st in sub:
        if K%t: continue
        for eps,se in sub:
            g=gcd(eps*t,M)
            mult=outside*g//eps
            assert mult*eps==outside*g
            if X%mult: continue
            j=X//mult; k=K//t
            if all((outside*j+(eps*t//g)*k*l)%p==0
                   for p,l in zip(P[:3],L) if g%p):
                got+=F(st*se,eps)
    want=F(gcd(K,M*outside)==1)*(F(X%outside==0)-F(1,outside))
    for p,l in zip(P[:3],L):
        want*=F((X+K*l)%p==0)-F(1,p)
    assert got==want,(K,X,L,got,want)
# Verify one-shared implications with enlarged toy c, and distinguish n sharing b.
for b,B,Bp,c in ((7,11,13,151),(11,7,13,157)):
    for n,np in product(range(-45,46),repeat=2):
        if (n*Bp-np*B)%c: continue
        assert ((n*Bp-np*B)==0)==(n%B==0)==(np%Bp==0)
        if n%b==np%b==0: assert n==np==0
for c,p,q,t,d,z in product((37,41),(7,11),(13,17),range(-3,4),range(-3,4),range(3)):
    for n in (p*t,q*t):
        actual=ft(F(n*z*inv(p*q,c),c)+F(n*d*inv(p,q),q))
        stripped=(ft(F(t*z*inv(q,c),c)+F(t*d,q)) if n==p*t
                  else ft(F(t*z*inv(p,c),c)))
        assert abs(actual-stripped)<1e-9
cols=[]
for z,s,Q in product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))):
    h=z+s+Q-1; d=F(".081"); a=F(".0027")
    cols.append((d+h-s+(h-s/2)/2,d+2*h-2*s,d+2*h-z-s,
                 3*h+F(3,2)*d-2*z,3*h+d+a-2*s,3*h+2*d-3*s))
out=tuple(map(max,zip(*cols)))
assert out==tuple(map(F,("-.06512875","-.2139","-.203765","-.000395","-.058465","-.28035"))),out
print("primitive-shell epsilon/t, shared and strip identities, corners:",*[float(x) for x in out])
