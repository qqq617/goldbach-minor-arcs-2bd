"""Finite sign/CRT checks and exact corners for the positive n-projection."""
from cmath import exp
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, pi

@lru_cache(None)
def roots(c):
    return tuple(exp(2j*pi*j/c) for j in range(c))

def e(c,k):
    return roots(c)[k%c]

@lru_cache(None)
def units(c):
    return tuple(x for x in range(c) if gcd(x,c)==1)

@lru_cache(None)
def S(c,a,b):
    return sum(e(c,a*x+b*pow(x,-1,c)) for x in units(c))

def Fourier(A):
    c=len(A)
    return [sum(z*e(c,b*x) for b,z in enumerate(A) if z) for x in range(c)]

def center(A,primes):
    c=len(A)
    for t in primes:
        u=c//t
        A=[a-sum(A[(b+k*u)%c] for k in range(t))/t
           for b,a in enumerate(A)]
    return A

local=0
for t in (3,5,7,11):
    for v,B,C in product(units(t),range(t),range(t)):
        lhs=sum(e(t,B*pow(x,-1,t)-C*pow(x+v,-1,t))
                for x in units(t) if gcd(x+v,t)==1)
        w=pow(v,-1,t)
        rhs=e(t,-w*(B+C))*S(t,w*C%t,w*B%t)-1
        assert abs(lhs-rhs)<1e-8
        local+=1
assert local==1622

crtc=centered_c=partial=poisson=0
for primes in ((2,3,5),(3,5,7),(3,5,11)):
    c=primes[0]*primes[1]*primes[2]
    for v,B,C in product(units(c),(-5,-1,0,1,3,7),(0,1,2,5,7,9)):
        lhs=sum(e(c,B*pow(x,-1,c)-C*pow(x+v,-1,c))
                for x in units(c) if gcd(x+v,c)==1)
        rhs=1
        for t in primes:
            w=pow(c//t*v,-1,t)
            rhs*=e(t,-w*(B+C))*S(t,w*C%t,w*B%t)-1
        assert abs(lhs-rhs)<2e-8
        crtc+=1
    for phase in (1,2,3):
        A=[0j]*c
        for q,k in product((7,11,13,17),(-4,-2,-1,1,2,3,5)):
            if gcd(q,c)==1:
                A[(phase*k*pow(q,-1,c))%c]+=e(17,q*phase+k)
        A0=center(A,primes)
        AH=Fourier(A); AH0=Fourier(A0)
        energy=sum(abs(z)**2 for z in A0)
        assert all(abs(AH0[x])<1e-8 for x in range(c) if gcd(x,c)>1)
        assert abs(sum(abs(AH[x])**2 for x in units(c))-c*energy)<1e-7
        ts=[]
        for v in range(c):
            val=sum(AH[pow(x,-1,c)]*AH[pow(x+v,-1,c)].conjugate()
                    for x in units(c) if gcd(x+v,c)==1)
            assert abs(val)<=c*energy+1e-7
            if v==0:
                assert abs(val-c*energy)<1e-7
            ts.append(val)
            partial+=1
            if gcd(v,c)==1:
                iv=pow(v,-1,c)
                pure=sum(AH0[(pow(y,-1,c)-1)*iv%c]
                         *AH0[(1-y)*iv%c].conjugate() for y in units(c))
                assert abs(val-pure)<1e-7
                centered_c+=1
        # Arbitrary non-even discrete test also checks the sign in Poisson.
        W=[1+((3*n+phase)%11)/17 for n in range(c)]
        K=[sum(AH[pow(x,-1,c)]*e(c,-n*x) for x in units(c))
           for n in range(c)]
        rhs=sum(sum(W[n]*e(c,n*v) for n in range(c))*ts[v]
                for v in range(c))
        assert abs(sum(W[n]*abs(K[n])**2 for n in range(c))-rhs)<1e-5
        poisson+=1
assert (crtc,centered_c,partial,poisson)==(4896,408,900,9)

C=tuple(product(*(tuple(map(F,p)) for p in (
    (".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),
    (".062450",".062500"),(".062450",".062500")
))))
ordinary=[-1,-1]
trim=[-1,-1]
minJ=1
for n,d,j,pi,po,ei,eo in C:
    P=d+j; J=eo-j; R=po-d; I=ei-j+pi-d; S0=J+R
    H=P+I+S0+n-1; C0=n+S0; K=H+I; target=2*n+2*I+S0
    minJ=min(minJ,J)
    base=(C0+n)/2+I+H-target
    vals=(base+C0,base+I+K/2)
    for i,val in enumerate(vals):
        ordinary[i]=max(ordinary[i],val)
        trim[i]=max(trim[i],val-J/2)
assert tuple(ordinary)==tuple(map(F,(".0038925",".0178025")))
assert minJ==F(".059830")
assert max(ordinary)-minJ/2==F("-.0121125")
assert tuple(trim)==tuple(map(F,("-.0273575","-.0134475")))
print(local,crtc,centered_c,partial,poisson,len(C),tuple(trim))
