"""CRT cancellation in pooled outer R, primitive records, and rational corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

crt=0
for u,p,r,ell,g,A,q,v,lam in product(
    (23,29),(5,7),(47,53),(8,9),(-3,-2,-1,1,2,3),(11,19),(3*31,13*37), (1,5,7,47,53), (1,5,7,47,53,5*47,7*53)
):
    c=u*p*r; full=p*r
    if full%v or full%lam or gcd(v,lam)>1:
        continue
    d=u-ell*g
    if gcd(d*g*A*q,c)!=1:
        continue
    b=full//(v*lam)
    for k in (-3,1,2):
        left=A*g*pow(d*full,-1,u)
        newleft=A*g*pow(d*v*b,-1,u)
        assert (left*lam-newleft)%u==0
        if b>1:
            oldright=A*g*lam*k*pow(d*q*(c//b),-1,b)
            newright=A*g*k*pow(d*q*u*v,-1,b)
            assert (oldright-newright)%b==0
        crt+=1
assert crt>0

pool={}
for s,t,b,h,R in product((33,41),(91,95),(1,7),range(-15,16),(47,53,59,61,67)):
    if gcd(s,t)!=1 or gcd(h,s)!=1 or gcd(R,s*t*b)!=1:
        continue
    assert gcd(h,R)==1
    for H in range(-15,16):
        if gcd(H,t)!=1:
            continue
        kap=h*t-H*s
        if not kap or kap%(b*R):
            continue
        k=kap//(b*R)
        if gcd(k,s*t)!=1:
            continue
        for h0,r0 in pool.setdefault((s,t,b,k),[]):
            det=h*r0-h0*R
            assert det and det%s==0
        pool[s,t,b,k].append((h,R))
assert sum(map(len,pool.values()))>0

co=((".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),(".062450",".062500"),
    (".062450",".062500"))
corners=tuple(product(*(tuple(map(F,p)) for p in co)))
maxima={}
for n,d,a,pi,po,ei,eo in corners:
    P=d+a; J=eo-a; R=po-d; I=ei-a+pi-d; S=J+R
    H=P+I+S+n-1; FF=n-P; K=H+I; target=2*n+2*I+S
    vexp=lambda m: (J if m&1 else 0)+(R if m&2 else 0)
    for v,lam in product(range(4), repeat=2):
        if v&lam:
            continue
        b=S-vexp(v|lam); L=vexp(lam); C=n+b
        M=0 if b==S else n if b==0 else max(0,FF+n-b)
        E=2*H if lam==0 else 2*H-J if lam==1 else H
        W=L
        if lam&2:
            W-=R
            E+=R+max(0,H+R-I)
        T=(F(".220")-n)/2+W+(2*n+b+M+E)/2+I-target
        for key,z in enumerate((T+C,T+I+(K-L)/2)):
            idx=(v,lam,key)
            maxima[idx]=max(maxima.get(idx,-100),z)
want=(F("-.0161325"),F("-.0022225"))
assert tuple(max(z for idx,z in maxima.items() if idx[2]==k) for k in (0,1))==want
assert tuple(maxima[0,0,k] for k in (0,1))==want
print(crt,"CRT cases,",sum(map(len,pool.values())),"primitive pool records,",len(corners),"exact corners")
