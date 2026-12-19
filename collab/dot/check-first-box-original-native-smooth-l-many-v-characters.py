"""Mirror wide packet: canceled modulus, progression, lattice, exact powers."""
from fractions import Fraction as F
from itertools import product
from math import gcd

finite=0
for u,R,p,g,l,j,v,q,A in product(
 (23,29),(47,53),(5,7),(-3,-2,-1,1,2,3),(3,5,7),(-7,-3,-1,2,11),
 (1,5,7),(11,13),(17,19)):
    if p%v:
        continue
    d0=u-l*g; dj=d0-j*g
    assert (u-d0)%abs(g)==0 and (u-d0)//g==l
    assert (dj%u==0)==(l+j==0)
    for lam in (u,u*p):
        if (u*p)%(v*lam):
            continue
        b=(u*p)//(v*lam)
        if gcd(A*g*q*dj,u*R*p)!=1:
            continue
        assert (A*g*lam*pow(dj*u*p,-1,R)-A*g*pow(dj*v*b,-1,R))%R==0
        if b>1:
            assert (A*g*lam*pow(dj*q*u*p*R//b,-1,b)-A*g*pow(dj*q*R*v,-1,b))%b==0
        finite+=1
assert finite

pool={}
for s,t,b,h,u in product((33,41),(91,95),(1,7),range(-11,12),(23,29,37,43,47)):
    if gcd(s,t)!=1 or gcd(h,s)!=1 or gcd(u,s*t*b)!=1:
        continue
    assert gcd(h,u)==1
    for H in range(-11,12):
        if gcd(H,t)!=1:
            continue
        kap=h*t-H*s
        if not kap or kap%(b*u):
            continue
        k=kap//(b*u)
        if gcd(k,s*t)!=1:
            continue
        for h0,u0 in pool.setdefault((s,t,b,k),[]):
            det=h*u0-h0*u
            assert det and det%s==0
        pool[s,t,b,k].append((h,u))
assert sum(map(len,pool.values()))>0

co=((".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),(".062450",".062500"),
    (".062450",".062500"))
corners=tuple(product(*(tuple(map(F,p)) for p in co)))
maxima={}; exc=[]; shift=[]
for n,d,a,pi,po,ei,eo in corners:
    P=d+a; J=eo-a; R=po-d; I=ei-a+pi-d; S=J+R
    H=P+I+S+n-1; FF=n-P; K=H+I; target=2*n+2*I+S
    val=lambda m:(n if m&1 else 0)+(J if m&2 else 0)
    shift.append(F(".001")+S-F(".385"))
    for v,lam in product(range(4),repeat=2):
        if v&lam:
            continue
        b=n+J-val(v|lam); L=val(lam); C=R+b
        M=0 if b==n+J else FF if b==n else n if b==0 else max(0,FF+n-b)
        E=2*H if lam==0 else 2*H-J if lam==2 else H
        W=L
        if lam&1:
            tmp=(F(".242")-R)/2+W+(n+R+b+M+E)/2+I-target-P/2
            exc.extend((tmp+C,tmp+I+(K-L)/2))
            W+=FF-n
            E+=n+max(0,H+n-I)
            M=max(0,n-b)
        base=(F(".242")-R)/2+W+(n+R+b+M+E)/2+I-target
        for key,z in enumerate((base+C,base+I+(K-L)/2)):
            idx=(v,lam,key)
            maxima[idx]=max(maxima.get(idx,-100),z)
assert tuple(max(z for idx,z in maxima.items() if idx[2]==k) for k in (0,1))==(
         F("-.0252"),F("-.0023725"))
assert max(shift)==F("-.021315") and max(exc)<F("-.0737")
print(finite,"CRT/progression examples,",sum(map(len,pool.values())),
      "primitive pool labels,",len(corners),"exact corners;",
      "exception",float(max(exc)))
