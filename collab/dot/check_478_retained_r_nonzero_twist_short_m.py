from itertools import product
from fractions import Fraction as F
from math import gcd

center=(146161,147033,147325,499179,60769,147650)
mx=[-10**12]*3
for shift in product((-5,5),repeat=6):
    a,b,c,w,e,s=[x+y for x,y in zip(center,shift)]
    nu=a+b+c; q=w+e; f=nu-q+s; h=nu+q+s-1000000
    assert h-s>=442 and f<s
    baseline=96*h+64*s+32*f-64*nu
    vals=(baseline+7*(4*s-2*h),baseline+7*(2*s-h)+57*43000,46*f-50*s)
    mx=[max(x,y) for x,y in zip(mx,vals)]
assert mx==[-1558470,-137611,-6083164]

def inv(n,m):
    return pow(n,-1,m) if m>1 else 0
counts=[0,0,0,0]
for r,s in ((11,13),(13,17),(17,19),(19,23)):
    p=r*s
    hset=[h for h in range(-(min(r,s)//3),min(r,s)//3+1) if h]
    for a,d,T1 in product((1,2,3,4,5,7),(1,2,3,4,5,r,s,p,2*p,3*s),
                            (1,5,12,43,131,541,1000)):
        if gcd(a,p)>1: continue
        b=gcd(d,p); q=p//b
        phases=[((d//b)*inv(a*h,q))%q for h in hset]
        if q>1:
            assert len(set(phases))==len(hset) and max(hset)-min(hset)<q
        else:
            assert all(t==0 for t in phases) and d>=p
        for i,h in enumerate(hset):
            assert (F(d*inv(a*h,p),p)-F(phases[i],q)).denominator==1
            counts[0]+=1
        exactComplete=sum(t==t1 for t,t1 in product(phases,repeat=2))
        assert exactComplete==(len(hset) if q>1 else len(hset)**2)
        counts[1]+=1
        if b==p:
            assert F(T1,d)*len(hset)**2<=max(T1,p)*len(hset)
            counts[2]+=1

for v,a in product((1,2,3,4,7,9,12,15,18,24,49,105,1009),(1,2,3,6,7,11,21,32)):
    pp=13*17
    parts={}
    for g in range(1,150):
        if g%a or gcd(g,pp)>1: continue
        b=gcd(v,g); z=g//b; num=((v//b)*inv(pp,z))%z
        assert gcd(num,z)==1
        assert (F(v*inv(pp,g),g)-F(num,z)).denominator==1
        if b not in parts: parts[b]=set()
        f=F(num,z)
        assert f not in parts[b]
        parts[b].add(f); counts[3]+=1
    for b,fs in parts.items():
        for x,y in product(fs,repeat=2):
            if x!=y:
                assert min(abs(x-y),1-abs(x-y))>=F(b*b,150*150)
print(mx,counts)
