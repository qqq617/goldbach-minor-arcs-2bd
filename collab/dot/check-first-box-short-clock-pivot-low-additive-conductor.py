#!/usr/bin/env python3
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import gcd, pi

def e(n,m):return exp(2j*pi*(n%m)/m)

loc=0
for ell in (2,3,4,5,6,8,9,10,12,15):
    units=[r for r in range(ell) if gcd(r,ell)==1]
    C=[sum(e(r*a,ell) for r in units)/ell for a in range(ell)]
    for T,k,l in product(range(ell),repeat=3):
        x=sum(C[(u*v-T)%ell]*e(-k*u-l*v,ell)
              for u,v in product(range(ell),repeat=2))/ell**2
        y=sum(e(-r*T-k*l*pow(r,-1,ell),ell) for r in units)/ell**2
        assert abs(x-y)<5e-12
        loc+=1

crt=read=zer=indeg=0
for p1,p2,p3,p4 in ((5,7,11,13),(7,11,13,17),(13,5,11,17)):
    QR=p1*p3*p4
    for ell,c,sgb,d,s,f,h,k in product(
            (2,p2,2*p2), (1,p2), (-2,-1,1,2), (-6,-4,2,3,6),
            (-8,-3,1,2,4), (1,2), (-4,-3,-1,1,2,4), (-7,-4,-1,1,4,7)):
        if (c==p2 and ell%p2==0) or gcd(ell*c*d*s*f,QR)>1 or gcd(c,s*f)>1: continue
        if h%p1==0 or k%p4==0: continue
        b=ell*c*sgb
        shifts=[
            (p1,b*h*pow(ell*p3*d,-1,p1)),
            (p3,b*h*pow(ell*p1*d,-1,p3)-b*k*pow(ell*p4*s*f,-1,p3)),
            (p4,-b*k*pow(ell*p3*s*f,-1,p4))]
        literal=sum((QR//p)*k0 for p,k0 in shifts)%QR
        R=s*f*p4*h-d*p1*k
        combined=(sgb*c*R*pow(d*s*f,-1,QR))%QR
        assert literal==combined
        crt+=1
        a1=(c*p4*h*pow(d,-1,p1))%p1
        a4=(-c*p1*k*pow(s*f,-1,p4))%p4
        P=p1*p4
        nu=(a1*p4*pow(p4,-1,p1)+a4*p1*pow(p1,-1,p4))%P
        if nu>P//2:nu-=P
        assert nu!=0 and 2*abs(nu)<P
        E=nu*d*s*f-c*R
        assert E%P==0
        assert ((nu-c*R*pow(d*s*f,-1,QR))%QR==0)==(E%p3==0)
        read+=1
        if E==0:
            assert k%(abs(s*f)//gcd(s*f,d))==0
            zer+=1
        # No second signed integer in a strict sub-P interval.
        assert all(abs(nu+j*P)>P//2 for j in (-1,1))
        indeg+=1
assert min(loc,crt,read,zer,indeg)>0

fake1=fake2=0
for A,b,d,s,f,u,w in product((5,18),(-11,-3,2,13),(-3,-1,2,4),(-3,1,2,4),(1,2),range(-8,9),range(-5,6)):
    if A%f or w==0:continue
    n=b+d*u;m=-b+s*f*w;edge=n*m-A*d*s
    if m==0:
        assert b==s*f*w and edge!=0
    if m!=0 and (n==0 or edge==0):
        assert not (n==0 and edge==0)
    fake1+=1
    num=f*w*n-A*d
    if num%b:continue
    U=num//b
    if U==0 or A%U:continue
    assert f*w*n==b*U+A*d
    if b*U+A*d==0:
        assert n==0 and b*U==-A*d
    else:
        assert n!=0 and (b*U+A*d)%(f*w)==0
    fake2+=1
assert fake2>0

ext=[('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),('.49995','.50000'),('.06245','.06250')]
vals=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in ext]):
    N=X+Y; B=p+e0-D; J=1-N-B; FF=N-B; U=B+J; L=F('.225'); loss=F('.008')
    vals.append([N+J-F('.001')-D-L-F('.004')-D,
                 F('.004')+L+2*D-U-D,
                 loss+F('2.5')*D+F('1.5')*L-1,
                 loss+F('3.5')*D+F('1.5')*L-1+FF-J,
                 L+U-1,L+D-1,
                 L+D+U-(N+J-F('.001'))-1,
                 L+D+N-(N+J-F('.001'))-1,
                 L+2*D-(N+J-F('.001'))-1])
cols=list(zip(*vals))
assert min(cols[0])==F('.007440')
assert max(cols[1])==F('-.160840')
assert max(cols[2])==F('-.154350') and max(cols[3])==F('-.134090')
assert max(cols[4])==F('-.184900') and max(cols[5])==F('-.574940')
assert max(cols[6])==F('-.621400') and max(cols[7])==F('-.801400') and max(cols[8])<0
print(f"{loc} normalized RAM/FFT rows; {crt} full composite-beta CRT phases; {read} primitive readbacks, {zer} integer zero carriers, {indeg} unique signed apertures")
print(f"{fake1}/{fake2} fake row checks; {len(vals)} corners: min beta gap {float(min(cols[0])):.6f}, main {float(max(cols[2])):.6f}/{float(max(cols[3])):.6f}, fake {float(max(cols[4])):.6f}")
