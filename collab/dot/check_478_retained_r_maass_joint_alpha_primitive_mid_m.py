from fractions import Fraction as F
from itertools import product
from math import gcd

cent=(146161,147033,147325,499179,60769,147650)
mx={}
for w in product((-5,5),repeat=6):
    a,b,c,p,e,s=[v+d for v,d in zip(cent,w)]
    nu=a+b+c; q=p+e; f=nu-q+s; h=nu+q+s-10**6; R=2*s-h
    E={"joint64":64*(h+2*s-nu+f)+25*(60000-R),
       "regular":2*f+120000-2*s,"L0":f+60000-2*s,
       "nowrap":60000-R,"mask_product":f+60000-s}
    for k,v in E.items(): mx[k]=max(mx.get(k,-10**10),v)
assert mx=={"joint64":-185219,"regular":-118808,"L0":-207049,
            "nowrap":-87153,"mask_product":-59404}

cnt=[0,0,0,0]
for rs,g,w,R,J in product((11*13,13*17,17*19),(2,3,5,7),(1,2,3,7),(4,7,11),(3,12,31,63,135)):
    if gcd(g*w,rs)>1: continue
    E=rs//R
    for e in range(-E,E+1):
        for n in range(-J,J+1):
            a=(n*pow(w*g*g,-1,rs)-e)%rs==0
            b=(n-w*g*g*e)%rs==0
            assert a==b
            if not a: continue
            if J+w*g*g*E < rs:
                assert n==w*g*g*e
                if n:
                    assert gcd(n,g)>1
                cnt[0]+=1
            else: cnt[1]+=1
    hits=sum(min(n%rs,(-n)%rs)<=E for n in range(-J,J+1))
    assert hits<=(2*E+1)*(2*J//rs+1)
    cnt[2]+=1
for p,g,U,X,Y in product((121,143,221),(2,3,5,7),(121,143,221),(12,31,95,217,755),(45,99,131,300)):
    if X>g*U: continue
    Q=p*U; L0=F(X*Y,Q); Bpole2=Y*p*g
    switched=F(U)*L0*F(Bpole2,Y*g*g)
    assert switched<=U*Y
    cnt[3]+=1
print(mx,cnt)
