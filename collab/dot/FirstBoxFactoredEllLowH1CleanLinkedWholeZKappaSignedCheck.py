from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(a,m):
    return pow(a,-1,abs(m)) if abs(m)>1 else 0

def frac(x):
    return x%1

C=dict(first_AP=0, recip=0, bucket=0, carrier_zero=0, reduced_period=0,
       original_vzero=0, short_off_inactive=0)

for d in (4,8,9,12,15,25,27,32,49,63,77,121):
    for kappa in [k for k in range(1,d+1) if d%k==0]:
        d1=d//kappa
        for p,q,z,a,j in product((127,131),(139,149),(-9,-1,1,7),(-3,-1,1,5),(-4,-1,0,1,3)):
            for nu in (-d+1,-3,-1,1,3,d-1):
                C0=(17*nu*inv(q,d1))%d1 if d1>1 else 0
                v=d1*j+p*C0
                t0=(-q*z*inv(d*kappa*a,p))%p
                assert (inv(d1,p)*v*t0+q*v*z*inv(d*d*a,p))%p==0
                if v==0:
                    assert nu%d1==0 and F(1,kappa)<=F(abs(nu),d)
                    C["original_vzero"]+=1
                C["first_AP"]+=1

for d,kappa,bd,p,p2,k,k2 in product((6,12,27,35,63,81),(1,2,3,5,7,9),
          (-73,-21,-8,-1,1,3,5,27,41),(7,11,13,17),(7,11,13,17),(-4,-1,1,3),(-5,-2,1,4)):
    if d%kappa or gcd(d*bd,p*p2)!=1:
        continue
    d1=d//kappa
    b=bd*kappa
    for om0 in {0,1%d1,d1-1}:
        for n in (-7,-1,0,1,12):
            lhs=F(k*(om0+d1*n)*inv(d*bd,p),p)
            rhs=-F(k*n*inv(p,b),b)-F(k*om0*inv(p,d*bd),d*bd)+F(k*(d1*n+om0),d*bd*p)
            assert frac(lhs-rhs)==0
            C["recip"]+=1
        Delta=k*p2-k2*p
        if Delta%b:
            continue
        D=Delta//b
        lhs=F(-om0*(k*inv(p,d*bd)-k2*inv(p2,d*bd)),d*bd)
        rhs=F(-om0*D*inv(p*p2,d1),d1)
        assert frac(lhs-rhs)==0
        C["bucket"]+=1
    if abs(b)>max(abs(k),abs(k2))*(p+p2):
        assert Delta==0 or Delta%b
        C["short_off_inactive"]+=1

for d1,kappa,bd,nu,a in product((1,3,5,9,15),(1,2,7,11),(-5,-1,1,6),
                                (-14,-9,-3,-1,1,3,9,14),(-5,-3,0,1,4)):
    d=kappa*d1
    if not 0<abs(nu)<d: continue
    omega=d*bd*a
    if omega==0 or (omega-nu)%d1: continue
    assert (nu%d1==0) and F(1,kappa)<=F(abs(nu),d)
    C["carrier_zero"]+=1

for bd,kappa,p,pp,k in product((35,49,77,91,119),(1,2,3,5,6),(5,7,11,13,17),
                               (23,29,31),(1,3,5)):
    if bd%p or kappa%p==0 or gcd(pp,kappa*bd)!=1: continue
    B=bd*kappa
    step=B//p
    assert frac(F(k*p*step*inv(pp,B),B))==0
    C["reduced_period"]+=1

assert F(".28720")+F(".28450")-F(".452920")==F(".118780")
assert F(".118780")-F(".027835")>F(".09")
print(C)
