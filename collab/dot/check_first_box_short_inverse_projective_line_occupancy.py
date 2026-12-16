from collections import defaultdict, Counter
from itertools import product
from math import gcd

S, V, N, P, A = 13, 3, 8, 3, 107
Us = tuple(u for u in range(N,2*N) if gcd(u,A)==1)
Rs = tuple(range(S,2*S))
Ls = tuple(range(P,2*P))
Zcap = N*S*V
qs = (13,17,13*17,13*19,17*19)
Bmax = {q:max(1,(q+S*V-1)//(S*V)) for q in qs}

def dirichlet(w,q,B):
    vals=[]
    for b in range(1,B+1):
        a=(2*b*w+q)//(2*q)
        h=b*w-a*q
        vals.append((abs(h),b,a,h))
    _,b,a,h=min(vals)
    g=gcd(a,b)
    assert h%g==0
    return a//g,b//g,h//g

counts=Counter()
lines=0
max_over_q={}
for q in qs:
    tab=defaultdict(list)
    for u,r,ell in product(Us,Rs,Ls):
        if gcd(u,ell)!=1 or gcd(u*r,q)!=1:
            continue
        z0=(-A*pow(ell,-1,u))%u
        for z in range(z0+u*((-Zcap-z0+u-1)//u),Zcap+1,u):
            w=(z*pow(u*r,-1,q))%q
            tab[w].append((u,r,ell,z))
    max_over_q[q]=max(map(len,tab.values()))
    for w,points in tab.items():
        a,b,h=dirichlet(w,q,Bmax[q])
        assert gcd(a,b)==gcd(b,q)==1
        assert h==b*w-a*q and abs(h)*(Bmax[q]+1)<=q
        lines+=1
        for u,r,ell,z in points:
            assert (b*z-u*r*h)%q ==0
            k=(b*z-u*r*h)//q
            d=gcd(u,b)
            assert (k-a*u*r)%b==0 and k%d==0
            assert (b*A+ell*q*k)%u==0 and b*A+ell*q*k!=0
            assert r%(b//d)==((k//d)*pow((a*u)//d,-1,b//d))%(b//d)
            rmax=min(2*S-1,(b*Zcap-q*k)//(u*h)) if h>0 else 2*S-1
            if h>0:
                assert r<=rmax
            if h<0:
                assert u*r*abs(h)<=b*Zcap+q*k
            counts["points"]+=1
            counts["h=0"]+=h==0
            counts["gcd>1"]+=d>1
            counts["k=0"]+=k==0
assert min(counts.values())>0
print(lines,"line charts;",dict(counts),"; peak toy occupancies",max_over_q)
