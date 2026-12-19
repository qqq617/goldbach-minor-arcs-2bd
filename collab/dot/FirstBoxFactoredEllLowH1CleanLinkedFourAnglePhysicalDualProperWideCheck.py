"""Exact proper-dual e/v projector and q-wave arc algebra."""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,prod
q=7
p=(11,13,17)
P=prod(p)
Z=5
A=31
phase=unit=nonunit=0

def divs(ps):
    return [(prod(z),(-1)**len(z)) for j in range(len(ps)+1) for z in combinations(ps,j)]

def check(d,C,B,piece,D,M,left):
    global phase
    r=sum(u*pow(v,-1,C) for u,v in piece)%C
    assert r==D*pow(M,-1,C)%C
    W=C//d
    assert (r%W==0)==(D%W==0)
    if D%W==0:
        for ell in (0,1,W-1):
            alpha=B+d*ell
            assert alpha%d!=0
            assert (left-F(alpha*r,C)).denominator==1
            phase+=1

for a in [z for j in range(3) for z in combinations(p,j)]:
    m=prod(a)
    spectators=[r for r in p if r not in a]
    s=prod(spectators)
    for js in product((-2,-1,1,2),repeat=len(a)):
        R=sum(j*(m//r) for j,r in zip(js,a))
        rslots=list(zip(js,a))
        for d,nu in product((8,9,32),(-2,-1,1,2)):
            for V,k in product((-23,-5,-1,1,5,23),(-8,-7,-2,-1,0,1,2,7,8)):
                if gcd(V,q*P)!=1:
                    continue
                D=q*R+k*m
                if D%V==0:
                    assert ((D//V)%q==0)==(k%q==0)
                if k%q==0:
                    continue
                val=0
                for e,mu in divs(spectators):
                    C=d*abs(V)*e
                    B=(1 if V>0 else -1)*A*nu*pow(Z*(s//e),-1,d)
                    L=F(A*nu*(D//V)*pow(Z*q*P,-1,d),d) if D%(V*e)==0 else None
                    check(d,C,B,[(k,q)]+rslots,D,q*m,L)
                    val+=mu*int(D%(V*e)==0)
                assert val==int(D%V==0 and gcd(D//V,s*q)==1)
                unit+=1
            for V1,k1 in product((-23,-5,-1,1,5,23),(-2,-1,0,1,2)):
                V=q*V1
                if gcd(V,P)!=1:
                    continue
                D1=R+k1*m
                val=0
                for (e,mu),(v,muv) in product(divs(spectators),((1,1),(q,-1))):
                    C=d*abs(V1)*e*v
                    B=(1 if V1>0 else -1)*A*nu*pow(Z*(q//v)*(s//e),-1,d)
                    L=F(A*nu*(D1//V1)*pow(Z*q*P,-1,d),d) if D1%(V1*e*v)==0 else None
                    check(d,C,B,[(k1,1)]+rslots,D1,m,L)
                    val+=mu*muv*int(D1%(V1*e*v)==0)
                assert val==int(D1%V1==0 and gcd(D1//V1,q*s)==1)
                nonunit+=1
assert phase and unit and nonunit
assert F('.468605')<F('.299890')+2*F('.14745')
assert F('.300185')+F('.152735')<F('.299890')+F('.289900')-F('.0054')
assert (F('.0085')+F('.300185')/2-F('.1698'))/2==F('-.00560375')
print(phase,unit,nonunit)