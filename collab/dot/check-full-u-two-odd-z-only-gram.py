"""Exact two-shift lift, physical selector, carry/diagonal and stripe checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd

p,q,u,R,pe,qe=11,13,5,19,17,23
D,c=p*q,u*R
lifts=left=carry=diag=0
def reps(v):
    return (-v//2+1,-1,0,1,v//2)
for Qe in (qe,1):
    Pe=pe*Qe
    for K,gp,gq,ep,eq,b in product(range(-1,2),reps(p),reps(q),reps(p),reps(q),
                                    (-Pe,-2,-1,0,1,2,Pe)):
        n=D*K+q*gp+p*gq
        m=D*b+Pe*(q*(ep-gp)+p*(eq-gq))
        A=Pe*D*K-m
        if A%R:
            continue
        B=A//R
        assert F(n,D)-(F(ep,p)+F(eq,q)+F(b,Pe))==F(R*B,D*Pe)
        assert F(m,D)+Pe*(F(gp,p)+F(gq,q))==b+Pe*(F(ep,p)+F(eq,q))
        assert (n*pow(p,-1,q)-gq)%q==0
        if Qe!=1:
            assert (R*B*pow(D*pe,-1,qe)+b*pow(pe,-1,qe))%qe==0
        for U in range(u):
            val=F(U*n,u*D)-F(U*gp*pow(u,-1,p),p)-F(U*gq*pow(u,-1,q),q)
            assert (val-F(U*n*pow(D,-1,u),u)).denominator==1
            left+=1
        if not B:
            assert (gp,gq)==(ep,eq) and b==Pe*K
            diag+=1
            carry+=int(b!=0)
        lifts+=1
assert carry and diag

checks=0
for h in range(-350,351):
    X=pe*h%c
    k=(pe*h-X)//c
    for j,w in ((p,5),(q,-4)):
        a=F(X*w*pow(j,-1,c),c)-F(w*pe*h,c*j)
        b=-F(w*(X*pow(c,-1,j)+k),j)
        assert (a-b).denominator==1
        assert ((X*pow(c,-1,j)+k)%j==0)==(h%j==0)
        checks+=1
    if h%D==0 and abs(h)<D:
        assert h==0 and X==0

for x,n in product(range(1,u),range(-R+1,R)):
    assert (p*q*n-R*x)%c!=0  # same-lift off-zero stripe on short n

for z,s,Q in product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))):
    h=z+s+Q-1
    assert h<s and 2*z>s+h     # origin saving, #573 m=1 square dominance
    assert (z+s)-(h-F(".0027"))<2*s  # short even h vs p q
print(lifts,"two-Z returns;",left,"u phases;",checks,"physical selectors;",
      diag,"lift diagonals including",carry,"nonzero carries")
