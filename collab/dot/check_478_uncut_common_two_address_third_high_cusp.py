from itertools import product
from fractions import Fraction as F
from math import gcd

z=0
for D,B in ((5*11,7*13),(5*11,7*13*3),(7*17,11*13*2),(3*7,11*17*5)):
    Db=pow(D,-1,B)
    Bb=(1-D*Db)//B
    for j in range(1,9):
        Q=B*j
        if gcd(Q,D)>1: continue
        for e in range(1,Q):
            if gcd(e,Q)>1:continue
            x=pow(D*e,-1,Q)
            y=(D*x*e-1)//Q
            a,b=D*Db*x-B*y,Bb*x+y
            c,d=D*(Db*Q-B*e),Bb*Q+D*e
            assert a*d-b*c==1 and c%(D*B)==0
            assert a+B*b==x and c+B*d==Q and Db*d-Bb*(c//D)==e
            z+=1
cof=0
for r,s,t1,t2 in ((5,7,11,13),(11,13,17,19),(7,11,13,17)):
    seen={}
    for h in range(1-min(r,s), min(r,s)):
        if not h:continue
        for l in range(-30,31):
            if not l:continue
            th=h*t1*t2+l*r*s
            assert seen.get(th,(h,l))==(h,l)
            seen[th]=(h,l)
    for J in (-71,-23,-9,9,23,71):
        Q=s*t2*abs(J)
        for k in (-4,-3,1,2,3,4):
            if gcd(k,Q)>1:continue
            for n in range(-7,8):
                e=1 if J>0 else -1
                assert (F(-n*pow(k,-1,Q)*J,Q)-F(-e*n*pow(k,-1,s*t2),s*t2)).denominator==1
                cof+=1

rows=[]
for a,b,c,pi,eta,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
    f=a+b+c-pi-eta+s
    for g in (f-1000,f):
        def expo(H,T):
            return F(5*s+H-1_000_000+max(0,T-2*s)+max(0,g+T-2*s),2)
        rows.append((expo(s,330000),expo(6000,400000),5*s+270000-1000000,
                     400000-3*s, 500000-4*s))
assert max(t[0] for t in rows)==F(-16439,2) and max(t[1] for t in rows)==F(-9047)
assert min(t[2] for t in rows)==8225 and max(t[3] for t in rows)<0 and max(t[4] for t in rows)<0
assert max(t[0] for t in rows)/2+1492==F(-10471,4)
assert max(t[1] for t in rows)/2+1492==F(-6063,2)
print(z,cof,len(rows))
