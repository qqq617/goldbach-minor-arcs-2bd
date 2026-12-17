from itertools import product
from math import gcd, isqrt

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def mobius(n):
    m=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            m=-m
            if n%p==0:
                return 0
        p+=1
    return m*(-1 if n>1 else 1)

ie=period=weights=0
for c in range(1,65):
    for f in divisors(c):
        for x in range(c):
            if gcd(x,f)!=1:
                continue
            total=sum(mobius(j) for j in divisors(c) if gcd(j,f)==1 and x%j==0)
            assert total==int(gcd(x,c)==1)
            ie+=1
        for j in divisors(c):
            if not mobius(j) or gcd(j,f)!=1:
                continue
            assert c%(j*f)==0
            ell=c//(j*f)
            for a in (-29,-4,0,1,2,4,17):
                # Geometric roots cancel unless ell|a; otherwise all lift
                # exponents are zero. This is the exact f-period count.
                values=[a*z%ell for z in range(ell)]
                if a%ell==0:
                    assert set(values)=={0}
                else:
                    mul=gcd(a,ell)
                    assert len(set(values))==ell//mul
                    assert all(values.count(z)==mul for z in set(values))
                period+=1

for u,V,j in product(range(1,97),(1,2,3,10,22,47,137,340),range(1,35)):
    if gcd(u,j)>1: continue
    x=sum(gcd(u,v)**2 for v in range(1,V+1) if v%j==0)
    bound=sum(d*d*(V//(j*d)) for d in divisors(u))
    assert x<=bound<=V*sum(divisors(u))//j
    weights+=1

pc=[]
for V,T,H in ((213700,443100,-1),(284400,443100,6000),(0,332800,-1),(0,404500,6000)):
    mx=-10**9
    for a,b,c,pi,eta,s in product(*[(x-5,x+5) for x in
                                    (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-pi-eta+s
        h=s if H<0 else H
        assert 0<h<T
        for g in (f-1000,f):
            for v,z,t,ch in product((0,V or g+2*s),(0,g),(0,h,T),(0,2000)):
                u=T-t
                beta=v-g-2*s
                C=min(t,h+max(0,t-2*s))
                K=(64*z+64*(5*s-1000000+ch+beta+C)
                    +64*max(0,v+t-4*s-2*z)
                    +32*max(0,1000000-ch+u-8*s-2*z)
                    +14*max(0,1000000-ch-beta-t-5*s-2*z))
                mx=max(mx,K)
    pc.append(mx)
assert pc==[-440384,-456064,-565696,-454016]
assert [x+381952 for x in pc]==[-58432,-74112,-183744,-72064]
print(ie,period,weights,pc)
