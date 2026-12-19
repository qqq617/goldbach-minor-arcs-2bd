"""Finite residue, modular coordinates and Gaussian return checks."""
import cmath
from math import ceil, cos, exp, gcd, pi, sqrt

def inv(x,b):
    return pow(x,-1,b) if b>1 else 0

def W(a,x,y):
    q=(x/a)**2+(a*y)**2
    r=(a*x)**2+(y/a)**2
    return 2*pi*a**(-11)*(
        ((x/a)**2-(a*y)**2)*exp(-pi*q)
        +((a*x)**2-(y/a)**2)*exp(-pi*r)
    )

def theta(a,X,Y,alpha):
    h=ceil(7+6*a*X)
    k=ceil(7+6*a*Y)
    return sum(W(a,m/X,n/Y)*cos(2*pi*alpha*m*n)/2
               for m in range(-h,h+1) for n in range(-k,k+1))

count=period=0
worst=0.
for b in range(1,10):
    for rho in range(b):
        if gcd(b,rho)!=1:
            continue
        r=inv(rho,b)
        a0, b0=-r,(r*rho-1)//b
        assert -a0*rho-b*b0==1
        for k in range(b):
            for ell in range(b):
                value=sum(cmath.exp(2j*pi*(rho*m*n+k*m+ell*n)/b)
                          for m in range(b) for n in range(b))
                assert abs(value-b*cmath.exp(-2j*pi*r*k*ell/b))<1e-9
                period+=1
        for a in (1,2):
            for X,Y in ((1.8,1.2),(2.3,.95),(1.2,1.8)):
                for beta in (-.11,-.014,0.,.021,.12):
                    L,eta=sqrt(X*Y),sqrt(X/Y)
                    T=beta*X*Y
                    D=sqrt(1+T*T)
                    Lp=b*D/L
                    z=rho/b+beta+1j/(X*Y)
                    znew=(a0*z+b0)/(b*z-rho)
                    anew=-r/b-T*X*Y/(b*b*D*D)
                    assert abs(znew-(anew+1j/Lp**2))<1e-10
                    err=abs(theta(a,X,Y,z.real)
                            -X*Y/(b*D)*theta(a,eta*Lp,Lp/eta,anew))
                    assert err<1e-10
                    worst=max(worst,err)
                    count+=1
assert (count,period)==(840,1263)
print(count,period,worst)
