from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

base=(146161,147033,147325,499179,60769,147650)
maxima={}
zero_max=-10**9
for signs in product((-1,1), repeat=6):
    a,b,c,p,e,s=[x+5*y for x,y in zip(base,signs)]
    n=a+b+c; q=p+e; f=n-q+s; h=n+q+s-10**6
    assert 0<f<s and h>s and 16*h>7*s
    assert h<2*s
    zero_max=max(zero_max,2*h-n-2*s)
    for i,j in product(range(3),repeat=2):
        if i+j:
            E2=2*h+2*(2-i-j)*s+f-2*n+max(0,500000-(4-j)*s)+max(0,f+h-i*s)
            maxima[i,j]=max(maxima.get((i,j),-10**9),E2)
assert maxima=={(0,1):-27820,(0,2):-175475,(1,0):-232510,(1,1):-470785,
                (1,2):-618440,(2,0):-556543,(2,1):-794798,(2,2):-942443}
assert zero_max < -439000

def mods(x,p):
    return x%p
def inv(x,p):
    return pow(x,-1,p) if p>1 else 0
def U(p):
    return [x for x in range(p) if gcd(x,p)==1]
r,r1,s,t=5,7,11,13
po=r*r1; Q=s*t; L=po*Q
counts=[0,0,0,0]
# CRT of d AP allows a common factor of u and A.
for u,g,A,X,k in product((2,3,4,8,9,16,17),(1,2,3,4),(6,24,71),range(1,26),range(-4,5)):
    cc=u*po
    if gcd(g,cc)>1 or gcd(X,cc)>1 or gcd(A,po)>1: continue
    d0=(A*g*inv(X,cc)*g*inv(g,cc)+u*cc*inv(cc,g))%(cc*g)
    assert d0%g==u%g and (d0*X-A*g)%cc==0
    delta=F(k*d0,cc*g)-F(A*k*inv(X,cc),cc)-F(k*inv(po,g),g)
    assert delta.denominator==1
    counts[0]+=1
# Exact phase polynomials: unit permutation means every nonzero local exponent once.
for u,B,D,A,n,k0 in product((2,3,4,8),(1,r,r1,po),(1,s,t,Q),(6,24,71),(1,17,19),(1,2,3)):
    if B*D==1: continue
    k=B*D*k0; P1=po//B; C=u*P1; R=B*Q//D; old=B*C
    v=n*inv(Q,old)
    assert gcd(R,C)==1 and R*P1==L//D
    for p in (r,r1):
        if B%p==0:
            # At p the k coefficient is zero, and the inverse term permutes nonzero exponents.
            fac=inv(old//p,p)
            assert A*k*fac%p==0
            assert sorted(v*fac*inv(x,p)%p for x in U(p))==list(range(1,p))
            counts[1]+=1
    old_row=[]; new_row=[]
    for x in U(C):
        old_row.append((A*D*k0*x + n*inv(B*Q,C)*inv(x,C))%C)
        new_row.append((A*k0*inv(R,C)*x+n*inv(x,C))%C)
    assert sorted(old_row)==sorted(new_row)
    counts[2]+=1
# IE: if k hits at least one prime, its 15-mask weight equals 1.
pr=(r,r1,s,t)
for k in range(0,2*L):
    weight=0
    for J in product((0,1),repeat=4):
        if not any(J): continue
        if all(not j or k%p==0 for p,j in zip(pr,J)):
            weight+=(-1)**(1+sum(J))
    assert weight==int(gcd(k,L)>1)
    counts[3]+=1
# Selberg inflation shares A only through the g divisor a1.
divtests=[0,0]
for a1,b1,P1,R,A,d in product((1,2,3,4,6,8,9,12,16,18,24),(1,5,25,35),
             (1,5,7,35),(11,13,143),(2,3,4,8,9,12,24,36,72,97),range(1,121)):
    if gcd(a1,b1*P1*R)>1 or gcd(A,b1*P1*R)>1 or gcd(R,b1*P1)>1: continue
    dA=gcd(d,A); d0=d//dA
    for v in range(1,A//dA+1):
        if (A//dA)%v: continue
        A1=A//(dA*v); ss=a1*b1*P1; q0=R*P1
        ga=gcd(a1,d*v); gb=gcd(b1*P1,d*v)
        qq=R*ss//gcd(ss,d*v)
        assert gb==gcd(b1*P1,d0) and d0%gb==0
        assert qq*ga*gb==q0*a1*b1
        assert gcd(qq,A1)<=a1//ga
        assert gcd(qq,A1)*A1*q0*q0<=gb*gb*A*qq*qq
        assert q0<=dA*d0*d0*v*qq
        divtests[0]+=1
        divtests[1]+=int(gcd(qq,A1)>1)
assert divtests[1]>0
print(maxima, zero_max, counts, divtests)
