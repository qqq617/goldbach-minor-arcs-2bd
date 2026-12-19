from fractions import Fraction as Q
from itertools import product
from math import gcd

ranges = [(".25995",".26005"),(".49995",".50000"),(".06245",".06250"),
          (".199815",".200060"),(".102950",".147000")]
rows=[]
for y,pi,e,d,w in product(*(tuple(map(Q,r)) for r in ranges)):
    q=pi+e; l=q-d; nu=y+w; f=nu-l; h=2*q+f-1
    rows.append(dict(f=f, gap=l-y, nuR=nu+d, hY=h-y, diagonal=2*f+h-y,
        dualzero=2*h-q, samemark=3*q+Q(13,4)*f-Q(7,4)-y/2,
        different=q+f+Q(3,2)*y-1+max(0,Q(1,4)+f/4-y)
                  +max(0,(10*y-27*h)/134,(20*y-67*h)/134),
        alternative=q+Q(5,4)*f+y/2-Q(3,4), X=10*y-27*h,W=20*y-67*h))
assert min(r["f"] for r in rows)==Q(".000215")
assert min(r["gap"] for r in rows)==Q(".102290")
for k,v in {"f":".044710","nuR":".607110","hY":"-.090440",
            "diagonal":"-.001120","dualzero":"-.223280","samemark":"-.0475175",
            "different":"-.0016875","alternative":"-.0016875"}.items():
    assert max(r[k] for r in rows)==Q(v)
assert max(r["X"] for r in rows)<0 and max(r["W"] for r in rows)<0

# Scope-specific finite test: l is a true composite e*V, t_i genuine
# primes. The scale comparison is verified separately above.
primes=[3,5,7,11,13,17,19,23,29,31,37,41,43]
left=[29,31,37,41,43,47,53,59,61]
accompanying=[7,11,13,17,19,23]
count=same=0
for Y1,Y2,p1,p2 in product(left,left,accompanying,accompanying):
    u,d=Y1*p1,Y2*p2
    if u<=d or gcd(u,d)!=1: continue
    for e,V in product((2,3,4,6,9,10,15),primes):
        l=e*V
        if (u-d)%l: continue
        for t1,t2 in product(primes,primes):
            delta=gcd(t1,t2)
            if gcd(l,t1*t2)!=1 or gcd(u,l*t1)!=1 or gcd(d,l*t2)!=1:
                continue
            if (u-d)%(l*delta): continue
            s,R,g=t1//delta,t2//delta,(u-d)//(l*delta)
            period=l*delta*s*R
            for A in (1,67,73):
                if gcd(A,period)!=1: continue
                i=pow(d*s,-1,u*R)
                numerator=A*(1+l*delta*g*s*i)
                assert numerator%u==0
                m=numerator//u
                assert (m*u-A)%(l*t1)==0 and (m*d-A)%(l*t2)==0
                assert Q(m,period)==Q(A,u*period)+Q(A*g*i,u*R)
                count+=1
                same+=t1==t2
print(len(rows),"corners;",count,"composite-l CRT rows;",same,"same-right rows")