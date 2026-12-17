from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

rng=Random(478732)
r,s,t1,t2=17,19,23,29
P,L=r*s,r*s*t1*t2
count=neg=common=div_arm=0
for _ in range(24000):
    k=rng.choice((-6,-5,-3,-2,-1,1,2,3,5,6))
    J=rng.randint(-100,100)
    kap=rng.choice([z for z in range(-18,19) if z])
    Jp=J+k*kap
    if not J*Jp or gcd(J,r)>1 or gcd(Jp,s)>1: continue
    g=gcd(J,Jp)
    if kap%g:continue
    J1,J1p=J//g,Jp//g
    assert gcd(J1,k)==1 and (J1p-J1)%k==0
    W=t1*rng.choice([z for z in range(-50,51) if z])
    Wp=t2*rng.choice([z for z in range(-50,51) if z])
    if (Wp-W)%k:continue
    h2=(Wp-W)//k
    Ab=h2*J-kap*W
    if Ab<=0 or gcd(Ab,L)>1:continue
    delta,b=rng.choice((1,2,3,4,6)),rng.choice((1,2,3,4,6))
    DD=delta*g
    if DD<=1:continue
    be=(pow(P,-1,DD)+DD//2)%DD-DD//2
    la=(1-P*be)//DD
    assert be and (1-P*be)%DD==0
    Gcd=gcd(h2,W)
    d=rng.choice([j for j in range(1,min(Gcd,50)+1) if Gcd%j==0])
    assert Ab%(d*g)==0
    f,fp=W//(d*t1),Wp//(d*t2)
    assert t2*J1*fp-t1*J1p*f==k*Ab//(d*g)
    for h in (-16,-12,-6,-3,-2,-1,1,2,3,6,12,16):
        if d*h*b%DD:continue
        h0=d*h*b//DD
        ell=h0*t1*t2*be
        assert ell!=0 and DD*ell-d*t1*t2*h*b*be==0
        assert d*h*b*la*t1*t2+ell*P==h0*t1*t2
        den=s*t2*J1
        z1=F(-h*b*la*(k*Ab//g)*pow(r*J1p,-1,abs(s*J1)),s*J1)
        z2=F(-ell*(k*Ab//(d*g))*pow(t1*J1p,-1,abs(t2*J1)),t2*J1)
        z3=F(-(k*Ab//(d*g))*h0*pow(r*J1p,-1,abs(s*J1)),s*J1)
        assert (z1+z2-z3).denominator==1
        assert F(d*t1*h*b,delta*J)*(be-F(1,P))-F(ell,t2*J1)==-F(d*t1*h*b,delta*J*P)
        count+=1
        neg+=int(J<0 or h<0 or ell<0)
        common+=int(g>1)
        div_arm+=int(d>1)

rows=[]
for a,b,c,pi,eta,s0 in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
    f=a+b+c-pi-eta+s0
    for G,(de,be) in product((f-1000,f),((0,0),(2000,0),(0,2000))):
        w=F(1_000_000-de-be+G+s0,2)
        v=F(1_000_000+G+6000-2*de)
        ex=G+6000+be-de
        rows.append((ex-w/12,ex-w/8+v/32,ex-w+v/2))
mx=tuple(max(row[i] for row in rows) for i in range(3))
assert mx==(F(-151941,12),F(-153529,32),F(-67153,2))
assert mx[1]/2+1492==F(-58041,64)
assert count>3000 and common>300 and div_arm>100
print(count,neg,common,div_arm,len(rows),mx,mx[1]/2+1492)
