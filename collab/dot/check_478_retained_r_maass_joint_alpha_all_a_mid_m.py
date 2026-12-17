from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt

def sqf(a):
    return all(a%(p*p) for p in range(2,isqrt(a)+1))

ct=[0,0,0,0]
for a,D in product(range(1,101),range(2,42)):
    if not sqf(a): continue
    b0=gcd(a,D*D); a0=a//b0; D0=D*D//b0
    assert gcd(a0,D0)==1 and D0%D==0
    for c in range(1,a+1):
        if a%c: continue
        g_c=gcd(c,D)
        assert gcd(c,D*D)==g_c and a0*g_c<=a
        for x in map(F,(0,1,3,9,33,121)):
            # Square of the factor without a^theta, prior to using a^(2theta)<a.
            lhs=F(c,a*a)*(1+x*F(a0*g_c,c))
            assert lhs<=F(1,a)*(1+x)
            ct[0]+=1
for p,a,D,w,J in product((11*13,13*17,17*19),(1,2,3,5,6,7,10,15,21),(2,3,4,5,7),
                       (1,2,3,6),(4,13,39,71)):
    if not sqf(a) or gcd(p,a*D*w)>1: continue
    b0=gcd(a,D*D); a0=a//b0; D0=D*D//b0
    R=7; W=p//R
    for j in range(-W,W+1):
        for n in range(-J,J+1):
            left=(a*n-w*D*D*j)%p==0
            right=(a0*n-w*D0*j)%p==0
            assert left==right
            if right:
                ct[1]+=1
                if a0*J+w*D0*abs(j)<p:
                    assert a0*n==w*D0*j and n%D0==0
                    if n: assert gcd(n,D)>1
                    ct[2]+=1
for p,D,l,C in product((11*13,13*17,19*23),range(2,19),range(1,100),(1,2,3,5,6,10,11,13,70)):
    if gcd(p,D)>1 or not sqf(C): continue
    assert ((C*p*l)%(D*D)==0)==(l%(D*D//gcd(C,D))==0)
    ct[3]+=1

base=(146161,147033,147325,499179,60769,147650)
mx={}
for sgn in product((-5,5),repeat=6):
    a,b,c,p,e,s=[a0+b0 for a0,b0 in zip(base,sgn)]
    nu=a+b+c;q=p+e;f=nu-q+s;h=nu+q+s-10**6; R=2*s-h
    z={"joint64":64*(h+2*s-nu+f)+25*(60000-R),
       "mask_product":f+60000-s,"m_grid":f-43000,"nowrap":60000-R,
       "regular":2*f+120000-2*s,"L0":f+60000-2*s}
    for k,v in z.items(): mx[k]=max(mx.get(k,-10**10),v)
assert mx=={"joint64":-185219,"mask_product":-59404,"m_grid":-14749,
            "nowrap":-87153,"regular":-118808,"L0":-207049}
print(ct,mx)
