from itertools import product, permutations
from fractions import Fraction as F
from math import gcd

frame = tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005", ".25995 .26005", ".199815 .20006",
    ".49995 .50000", ".06245 .06250"))
a, th, cut = F(".018"), F(7,64), F(".081")
rows={}
def record(k,v): rows[k]=max(rows.get(k,v),v)
for x,y,d,pi,e in product(*frame):
    n=x+y;c=n+d;f=c-pi-e;h=c+pi+e-1;v=pi-d;kj=v+3*d-n;yn=h+2*d-e
    G=f-a; B=a/2+e/2+h+d+(v+f)/2-3*n/2
    tv=6*d-yn
    record("t-full-small-mode",2*d-(1-2*th)*tv)
    record("restore-first-unit-constant",B+G/2-d)
    record("restore-first-unit-product",B+G/2-d+(kj+d-yn)/2+cut*th)
    for mid in (1,2):
        m=mid*d
        u=m+4*d-kj
        for position in ("first","second"):
            for local in (False,True):
                p1=d if position=="first" else 0
                p2=d if position=="second" else 0
                m1=m-(p1 if local else 0)
                m2=2*d-(p2 if local else 0)
                us=u-p1
                ts=tv-p2
                missing_first=G if m1==0 else 0
                collisions=max(0,2*d-h-m2)
                low1=0 if m1==0 else max(0,m1-(1-2*th)*us)
                low2=max(0,m2-(1-2*th)*ts)
                nm=f"M{mid}-{position}-local{int(local)}"
                record(nm+"-wrap1",m1-us)
                record(nm+"-wrap2",m2-ts)
                record(nm+"-constant",B-d+(missing_first+collisions+low1+low2)/2)
                record(nm+"-product",B-d+(missing_first+collisions+m+5*d-kj-yn)/2+cut*th)
for k,n in rows.items():
    assert n<0,(k,n)
    print(f"{k}: {float(n):.12f} [{n}]")

# Raw phase reduction for multiplying an output by a genuine q4 prime.
counts=[0,0,0]
for p,p1,r,r1 in permutations((5,7,11,13)):
    L=p*p1*r*r1;q1=p*r;q2=p1*r1
    for M in (p1,p*p1,q2):
        W=L//M
        for x in range(1,M):
            if gcd(x,M)>1:
                continue
            D=pow(x*W,-1,M)
            assert gcd(M,W)==1
            B=(x*D*W-1)//M
            assert x*D*W-M*B==1
            counts[0]+=1
            for w in (p,p1,r,r1):
                g=gcd(w,M)
                Md=M//g
                if Md>1:
                    assert gcd(w//g,Md)==1
                    for s in (1,2,3):
                        assert (F(D*w*s,M)-F((D%Md)*(w//g)*s,Md)).denominator==1
                        counts[1]+=1
                else:
                    assert F(D*w,M).denominator==1
                    counts[2]+=1
print("curves, primitive reduced local phases, vanished phases:", *counts)
