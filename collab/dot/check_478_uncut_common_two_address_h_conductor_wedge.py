from itertools import product
from math import gcd

def blocks(c,J1):
    cr=1
    m=c
    p=2
    while p*p<=m:
        q=1
        while m%p==0:
            q*=p
            m//=p
        if J1%p==0:
            cr*=q
        p+=1
    if m>1 and J1%m==0:
        cr*=m
    return cr,c//cr,gcd(c,J1)

hlabels=mixed=interior=0
for c,e,J1,k0 in product((1,4,8,9,12,49,60,84,225,300),(1,2,5),(-84,-13,-5,1,2,3,4,11,15,56,150),(1,2,5,9)):
    if gcd(J1,k0)>1: continue
    k=c*k0
    cr,ce,u=blocks(c,J1)
    for al in range(c):
        if gcd(al,c)>1: continue
        for n in (-5,-2,-1,0,1,4,7):
            kk=e*(al+c*n)
            J=e*c*J1
            Jp=J+k*kk
            if kk==0 or Jp==0 or gcd(J1,J1+k0*(al+c*n))>1:
                continue
            g0=gcd(J,Jp)
            ec=gcd(g0,kk)
            cc=g0//ec
            assert ec==e and cc==c and g0==e*c
            assert blocks(cc,J//g0)==(cr,ce,u)
            assert cr*ce==c and gcd(cr,ce)==1 and cr%u==0 and gcd(ce,J1)==1
            hlabels+=1
            mixed+=cr>1 and ce>1
            interior+=1<u<cr

actual=0
P,k0,r,s,t1,t2,f,kap=11,2,17,19,23,29,103,139
k=P*k0
W=t1*f
for j,h2 in product(range(1,40,2),range(319,4177)):
    if gcd(P*j,k0*kap)>1:
        continue
    J=P*P*j; Jp=J+k*kap
    Wp=W+k*h2
    A=h2*J-kap*W
    if A<=0 or A%2 or Wp%t2 or gcd(A,r*s*t1*t2)>1 or gcd(W,h2)>1:
        continue
    if J%(r*t1)==0 or Jp%(s*t2)==0 or gcd(J,r*t1)>1 or gcd(Jp,s*t2)>1:
        continue
    g0=gcd(J,Jp)
    e=gcd(g0,kap)
    assert g0==P and e==1 and blocks(g0//e,J//g0)==(P,1,P)
    assert J*Wp-Jp*W==k*A
    actual+=1

M=[-10**15]*3
maxH=-1
T=443100*4
for aa,b,c,p,eta,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
    f=aa+b+c-p-eta+s
    for g in (f-1000,f):
        for zr,ze in ((0,0),(g,0),(0,g)):
            for zu in (0,zr):
                Hmax=4*36900+2*zr+ze+3*zu
                maxH=max(maxH,Hmax)
                z=4*(zr+ze)
                zw=zr-zu
                for v,h,d,ch in product((0,4*(g+2*s)),(0,Hmax),(0,4*3100),(0,4*2000)):
                    assert 0<=h<4*s<8*s<T+d
                    beta=v-4*(g+2*s)
                    for x in (0,h,8*s,T+d):
                        ct=min(x,h+max(0,x-8*s))
                        base=(4*381952-128*d+128*zu+256*zw+64*(20*s-4000000+ch+beta+ct)
                              +32*max(0,4000000-ch+T-x-32*s-z)
                              +14*max(0,4000000-ch-beta-x-20*s-z))
                        al=max(0,2*(v+h-16*s-4*zu)+x-4*zr-4*g,
                                2*(v+h+x-24*s-4*g-4*zu))
                        na=max(0,v+h-16*s-4*zr-4*zu-8*ze,
                               v+h+x-24*s-4*zr-4*zu-8*ze,
                               h+4*g+x-16*s-8*zr-4*zu-8*ze,
                               h+4*g+2*x-24*s-8*zr-4*zu-8*ze)
                        vals=(base+256*ze,base+256*ze+32*al,base+384*ze+64*na)
                        M=[max(a,b) for a,b in zip(M,vals)]
assert M==[-5024704,-5024704,-134656]
assert maxH==288855
assert hlabels>10000 and mixed>3000 and interior>3000 and actual>100
print("pre-neutral fixed tags:",hlabels,"mixed",mixed,"interior",interior,"nonempty structured source",actual)
print("four-times native numerators",M,"over 1024000000","maxH",maxH,"/4000000")
