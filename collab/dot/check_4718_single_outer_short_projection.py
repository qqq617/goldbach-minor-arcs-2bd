"""Single-factor CRT-frequency restriction and budget checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd

regular=lock=0
for u,p0,v0,x,s in product((19,23),(3,5),(11,13),(1,5),(7*17,7*13,3*17)):
    c=u*p0*v0; c0=u*v0
    if gcd(c,s)==1:
        for a in range(-25,26):
            if a%p0: continue
            assert F(a*pow(s,-1,c)*x,c)%1==F((a//p0)*pow(s,-1,c0)*x,c0)%1
            regular+=1
    for z in range(v0):
        for j in range(-3,4):
            M=z+v0*j
            assert (x+u*M)%v0==0 if z==(-x*pow(u,-1,v0))%v0 else (x+u*M)%v0!=0
            assert x+u*M
            lock+=1
print("outer prime Fourier factor",regular,"artificial one-grid tests",lock)

rows=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in [
    (".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
    (".211499",".215501"),("0",".001965")]]):
    rho=eta-j; sig=pi+eta-d-j; h=y+sig+pi+eta-1; v=pi-d; f=y-d-j
    rows.append((2*rho-h,3*h-sig-3*rho-f,4*h-2*rho-2*y-f,
                 3*h-sig-4*rho-f,v+h-rho-2*y))
z=[max(r[i] for r in rows) for i in range(5)]
print("grid length, J0 vol1, J0 vol2, K0, fixed inner vol",z,[float(a) for a in z])
assert z==list(map(F,("-.048124","-.056878","-.007998","-.116764","-.132541")))

