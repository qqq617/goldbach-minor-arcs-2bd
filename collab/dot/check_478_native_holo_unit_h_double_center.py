from fractions import Fraction as F
from itertools import product
from math import gcd

phase=0; fibers=0
for r,s,rp,t in ((3,5,7,11),(5,7,11,13),(7,11,13,17),(11,13,17,19)):
    p=r*s
    U=[h for h in range(p) if gcd(h,p)==1]
    for l in (0,1,2,3,4):
        W={h:F((h+11*l)%19-9,((h+l)%5)+1) if min(h,p-h)<l*s+2 else F(0) for h in U}
        Er={h:sum(W[u] for u in U if u%s==h%s)/(r-1) for h in U}
        Es={h:sum(W[u] for u in U if u%r==h%r)/(s-1) for h in U}
        Eall=sum(W.values())/len(U)
        Z={h:W[h]-Er[h]-Es[h]+Eall for h in U}
        assert sum(v*v for v in Z.values())<=sum(v*v for v in W.values())
        assert sum(abs(v) for v in Z.values())<=4*sum(abs(v) for v in W.values())
        for q in (1,r,s):
            for z in range(q):
                assert sum(Z[h] for h in U if pow(h,-1,q)==z)==0
                fibers+=1
        for h in U:
            H=next(h+k*p for k in range(3) if gcd(h+k*p,rp*t)==1)
            assert gcd(H,r*s*rp*t)==1 and H%p==h

n=0; raw_zero=[0,0]; impossible=0
for r,s in ((3,5),(5,7),(7,11)):
    for b,a,j,mu,e,g,h0,sh in product(range(-3,4),range(-4,5),range(-3,4),range(-4,5),(-1,1),(1,2),(-2,-1,1,2),range(-2,3)):
        B=e*a+g*b
        J=e*mu+g*j
        A=-B*j-e*b*mu
        if min(A,B)<=0 or gcd(A*g,r*s)!=1: continue
        for i,z in enumerate((s,r)):
            h=h0+z*sh
            if (J*h-a)%r or (h*mu-B)%s: continue
            assert (J*h-a) and (h*mu-B)
            assert J*(h*mu-B)==(J*h-a)*mu+A*g
            if i==0:
                assert (h*mu-B)%s==(h0*mu-B)%s
                if h0*mu==B:
                    assert A%mu==0 and b==-e*(A//mu+h0*j)
                    raw_zero[0]+=1
            else:
                assert (J*h-a)%r==(J*h0-a)%r
                if J*h0==a:
                    assert A%J==0 and b==-A//J-e*h0*j
                    raw_zero[1]+=1
            n+=1
assert all(raw_zero)
print("exact centered fibres, shifted carrier cases, raw zero cases:",fibers,n,raw_zero)
