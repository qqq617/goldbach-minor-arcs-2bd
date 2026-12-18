from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, isqrt

def order_divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def mu(n):
    sign=1
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            n//=p
            if n%p==0: return 0
            sign=-sign
    return -sign if n>1 else sign

def divmonic(p,q):
    assert q[-1]==1
    p=list(p)
    out=[0]*max(0,len(p)-len(q)+1)
    for k in range(len(p)-len(q),-1,-1):
        a=p[k+len(q)-1]
        out[k]=a
        if a:
            for j,b in enumerate(q):
                p[k+j]-=a*b
    return tuple(out), tuple(p[:len(q)-1])

@lru_cache(None)
def phi(n):
    p=(-1,)+(0,)*(n-1)+(1,)
    for d in order_divisors(n)[:-1]:
        p,r=divmonic(p,phi(d))
        assert not any(r)
    return p

def chi(x,d):
    if d==1: return 1
    v=x%d
    if not v: return 0
    return 1 if v in {k*k%d for k in range(1,d)} else -1

G=CRT=AP=0
for d,v in product((1,3,5,7,11),range(1,105)):
    if v%d: continue
    R=v//d
    for n in range(-v,v+1,2):
        check=[0]*v
        for x in range(v):
            if gcd(x,v)==1: check[(n*x)%v]+=chi(x,d)
        for e in order_divisors(R):
            if gcd(e,d)>1 or mu(e)==0: continue
            L=R//e
            if n%L: continue
            for x in range(d):
                check[(v//d*(n//L)*x)%v]-=mu(e)*chi(e,d)*L*chi(x,d)
        assert not any(divmonic(check,phi(v))[1])
        G+=1

for q,p in product(range(2,24),(3,5,7,11)):
    if gcd(q,p)>1: continue
    c=q*p
    for z in range(1,c):
        if gcd(z,c)>1: continue
        for n in (-17,-6,0,13,29):
            x=n*pow(z,-1,c)
            lhs=(p*pow(p,-1,q)*n*pow(z,-1,q)+q*pow(q,-1,p)*n*pow(z,-1,p))%c
            assert lhs==x%c
            v=n*pow(q,-1,p)
            cq=[0]*p
            for j in range(1,p): cq[(j*v)%p]+=1
            cq[0]-=(-1 if n%p else p-1)
            assert not any(divmonic(cq,phi(p))[1])
            if gcd(n, q)==1:
                assert gcd(n*pow(p,-1,q),q)==1
            CRT+=1

for g,ea,eb,start in product(range(1,13),(0,1),(0,1),range(11,81,7)):
    a,b,s,t,z=17,19,43,47,101
    if gcd(g,z*s*t)>1: continue
    M=g*a**ea*b**eb
    R=[p for p in range(M)
       if (p*s-z)%g==0 and (not ea or (p*s-z)%a==0)
       and (not eb or (p*t-z)%b==0)]
    assert len(R)==1
    J=[p for p in range(start,start+3*M+5)
       if (p*s-z)%g==0 and (not ea or (p*s-z)%a==0)
       and (not eb or (p*t-z)%b==0)]
    assert len(J)<=1+(3*M+4)//M
    assert all(p%M==R[0] for p in J)
    AP+=1

corners=[]
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),
        ('.25995','.26005'),('.199815','.20006'),('.5624','.5625')]]):
    nu=x+y
    f=nu+d-q
    h=2*q+f-1
    corners.append((2*h-nu,2*h-nu-d,2*h-nu+F('.063'),2*h-nu-d+F('.264'),
                    f+F('.018')-x,F('.018')+h-y))
m=list(map(max,zip(*corners)))
assert m[:4]==list(map(F, ['-.064780','-.264840','-.001780','-.000840']))
assert max(m[4:])<0
print('Gauss/CRT/AP identities', G,CRT,AP)
print('exact corners', len(corners),m)
