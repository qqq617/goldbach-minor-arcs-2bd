"""Exact arithmetic and endpoint checks for the physical convolution Gram."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from math import gcd
from itertools import product

C0,C1,Q0,Q1,N0,N1,M0,M1=map(F,(".559780",".562500",".437500",".440220",
                                 ".409900",".410100",".589900",".590100"))
A0,A1,Y0,Y1=map(F,(".484900",".486500",".511000",".512500"))
S0,S1=A0-C1,A1-C0
B1=M1-Y0
B2=-S0
T=2-Y1-A1
assert (T, Y1+A1-1) == (F("1.001"),F("-.001"))
assert 2*max(N1+B1,Q1+B2)+B1+B2-3*F(".065") == F(".997340") < T
assert C1+B1+B2==F(".719200") < T
assert max(N1+B1,Q1+B2)+B1+B2+F(".320000") == F(".994520") < T
assert 2*Q1-M0-N0-S0 < F("-.041")
assert Q1-A0 < F("-.044")
assert 1-C0-Y0 < F("-.070")
assert max(2*Q1+B2-N0,Q1+B1)<M0
assert N1-Q0+max(2*Q1+B2-N0,Q1+B1)<C0
assert Y1-C0==F("-.047280")
assert S1==F("-.073280")

# One integer Fourier mode in the periodized k cutoff: the q-average
# selects the literal original address, after the exterior theta phase.
from cmath import exp
from math import pi
for q in range(2,19):
    for U in range(2,23):
        if gcd(U,q)!=1:
            continue
        A,theta,inv=101,F(7,93),pow(U,-1,q)
        for m1 in range(5,20):
            numer=U*m1-A
            if numer%q==0:
                c1=(A-U*m1)//q
                assert all((F(A,q)*theta-A*k*F(inv,q)+m1*F(k,q)-m1*theta*F(U,q)-c1*theta).denominator==1 for k in range(q))
            else:
                step=F(m1-A*inv,q)
                assert step.denominator>1 and (q*step).denominator==1
                assert abs(sum(exp(2*pi*1j*float(k*step)) for k in range(q)))<1e-10

rows=defaultdict(list)
for A,U,q,c in product(range(101,141),range(2,10),range(6,21),range(3,19)):
    if gcd(U,A)*gcd(q,A)*gcd(U,q)!=1:
        continue
    m,r=divmod(A-q*c,U)
    if r==0 and m>0:
        rows[A].append((U,q,m,c))
out=Counter()
for A,items in rows.items():
    for U,q,m,c in items:
        for Up,qp,mp,cp in items:
            r,s=mp-m,cp-c
            if (U,q,m,c)==(Up,qp,mp,cp):
                out["complete repeat"]+=1
                continue
            assert (m-A*pow(U,-1,q))%q==(mp-A*pow(Up,-1,qp))%qp==0
            if r==s==0:
                h=gcd(m,c)
                assert h and A%h==0 and (U-Up)%(c//h)==0 and (q-qp)%(m//h)==0
                out["same integer pair"]+=1
            elif s==0:
                D=A*(Up-U)+U*Up*r
                assert D and D%c==0
                out["same c"]+=1
            elif r==0:
                D=A*(qp-q)+q*qp*s
                assert D and D%m==0
                out["same m"]+=1
            else:
                g=gcd(r,s)
                r0,s0=r//g,s//g
                z=s0*m-r0*c
                assert z==s0*mp-r0*cp
                k1,k2=r0*U+s0*q,r0*Up+s0*qp
                D=A*(k2-k1)+g*k1*k2
                assert (Up-U)*r+(qp-q)*s==g*(k2-k1)
                if abs(s0)<min(U,Up):
                    assert k1 and k2
                i = min((i for i in range(-abs(r0),abs(r0)+1)
                         if (1+i*s0)%r0==0),key=abs)
                j0 = (1+i*s0)//r0
                xx=i*U+j0*q
                y=-i*c+j0*m
                assert k1*y-z*xx==A
                if r0*s0>0:
                    assert abs(xx)<=2*abs(k1)
                else:
                    assert abs(z)==abs(s0)*m+abs(r0)*c
                if z:
                    assert D%z==0
                if not D:
                    assert (A+g*k1)*(A-g*k2)==A*A
                out["mixed shift line"]+=1

print(dict(out))
