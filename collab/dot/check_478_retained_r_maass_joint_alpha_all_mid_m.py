from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,lcm
from functools import lru_cache

def mu(n):
    p=2; s=1
    while p*p<=n:
        if n%p==0:
            n//=p; s=-s
            if n%p==0: return 0
        p+=1
    return -s if n>1 else s

def trim(a):
    while a and not a[-1]: a.pop()
    return a

def reduce(a,b,quotient=False):
    a=trim(a[:]); q=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        j=len(a)-len(b); v=a[-1]
        q[j]=v
        for i,c in enumerate(b): a[j+i]-=v*c
        trim(a)
    if quotient:
        assert not a
        return q
    return a

@lru_cache(None)
def cyclotomic(n):
    a=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0: a=reduce(a,list(cyclotomic(d)),True)
    return tuple(a)

gauss_tests=0
choices=[
    (3,2,{1:0,2:1}),(4,2,{1:0,3:1}),
    (5,4,{1:0,2:1,4:2,3:3}),
    (7,6,{pow(3,j,7):j for j in range(6)}),
    (8,2,{1:0,3:1,5:1,7:0}),
    (1,1,{0:0})
]
for d,o,chi in choices:
    for w in range(1,21):
        g=d*w; N=lcm(g,o); poly=[0]*N
        for x in range(g):
            if gcd(x,g)==1:
                poly[(x*(N//g)+chi[x%d]*(N//o))%N]+=1
        if gcd(w,d)==1 and mu(w):
            for y in range(d):
                if gcd(y,d)==1:
                    poly[(y*(N//d)+(chi[y%d]+chi[w%d])*(N//o))%N]-=mu(w)
        assert reduce(poly,list(cyclotomic(N)))==[]
        gauss_tests+=1

ap=[0,0,0]
for k,g in product(range(1,301),range(1,121)):
    b=gcd(k,g); q=g//b; j=k//b
    assert gcd(j,q)==1
    for P in (143,187,221):
        if gcd(g,P)>1: continue
        assert (F(k*pow(P,-1,g),g)-F(j*pow(P,-1,q),q)).denominator==1
        # q-unit expansion can be restricted to (e,d)=1 against any primitive d-char.
        for d in range(1,q+1):
            if q%d or gcd(j,d)>1: continue
            assert sum(mu(e) for e in range(1,gcd(j,q)+1)
                       if gcd(j,q)%e==0 and gcd(e,d)==1)==int(gcd(j,q)==1)
            for e in range(1,q+1):
                if q%e==0 and gcd(e,d)==1:
                    assert b*e<=g and gcd(b*e,P)==1
                    ap[2]+=1
        ap[0]+=1
for G1 in range(1,150):
    for d in range(1,2*G1+1):
        assert d*(1+F(G1,d))<=3*G1
        ap[1]+=1

cent=(146161,147033,147325,499179,60769,147650)
mx=-10**12
for w in product((-5,5),repeat=6):
    a,b,c,p,e,s=[v+d for v,d in zip(cent,w)]
    nu=a+b+c; q=p+e; f=nu-q+s; h=nu+q+s-10**6
    mx=max(mx,64*(h+2*s-nu+f)+25*(60000-2*s+h))
assert mx==-185219
print(gauss_tests,ap,mx)
