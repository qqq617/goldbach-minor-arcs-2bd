#!/usr/bin/env python3
"""Exact level/frequency and exponent audit for #478 all-AP holomorphic band."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm

freq_n=0
for G,a,d0v,P in product(range(1,14),range(1,15),range(1,22),(1,7,31)):
    groups={}
    for g in range(G,2*G):
        if g%a or gcd(g,P)>1:continue
        dl=gcd(g,d0v)
        fr=Q(d0v*(pow(P,-1,g) if g>1 else 0),g)%1
        assert fr.denominator==g//dl
        groups.setdefault(dl,[]).append((g,fr))
    for dl,v in groups.items():
        for i,(g,x) in enumerate(v):
            for gp,xp in v[:i]:
                assert lcm(g//dl,gp//dl)==lcm(g,gp)//dl
                d=min(abs(x-xp),1-abs(x-xp))
                assert d>=Q(a*dl,g*gp)>0
                freq_n+=1

# Verify crossings of the holomorphic numerator Γ(w+(k−1)/2);
# denominator reciprocal Γ has no poles. Fixed real endpoints.
small_kernel=[]
for k in range(2,50,2):
    for guess,stop in [(Q(1,2),Q(-3,4))]+([(Q(3,2),Q(-7,4))] if k>=4 else []):
        powers=[Q(k-1,2)+j for j in range(6) if Q(k-1,2)+j < -stop]
        assert all(x>=guess for x in powers) and -stop>=guess
        small_kernel.append((k,guess,powers))

B=(146161,147033,147325,499179,60769,147650)
den=10**6;M={}
def keep(k,v):M[k]=max(M.get(k,Q(-100)),v)
for eps in product((-5,5),repeat=6):
    a,b,c,pi,e,s=[Q(x+i,den) for x,i in zip(B,eps)]
    n=a+b+c;q=pi+e;f=n-q+s;h=n+q+s-1;r=2*s-h
    assert 1+f+h-2*n-2*s==0
    B0=h+2*s-n
    keep('All even weights',B0+Q(144000,den)-r)
    keep('Weight at least four',B0+2*(Q(145500,den)-r))
    keep('Entire physical band criterion',B0-Q(3200,den))
    keep('All-a example z cutoff',B0-Q(17400,den)+f/2)
    keep('A priori physical T/L',f+r+Q(110000,den)-2*s)
    keep('Large sieve residual / main',f/2-s)
    keep('Old beta period reciprocal ratio',f-Q(43000,den))
    keep('Holo higher y over physical T',Q(145500,den)-r)
    keep('Alpha K/L',f-2*s)
for k,v in M.items(): assert v<0, (k,v)
assert M['All even weights']==Q(-240,den)
assert M['Weight at least four']==Q(-403,den)
assert M['Entire physical band criterion']==Q(-277,den)
assert M['All-a example z cutoff']==Q(-723,2*den)
assert M['Old beta period reciprocal ratio']==Q(-14749,den)
print('exact:',freq_n,'circular-spacing pairs;',len(small_kernel),'holomorphic contour cases; 64 corners')
for k,x in M.items():print(k,x,float(x))
