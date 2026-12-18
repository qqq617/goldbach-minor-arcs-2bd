"""Exact algebra and corners for the cuspidal old-layer bound, not the analytic inputs."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

def ds(n): return [t for t in range(1,n+1) if n%t==0]
def facts(n):
    d={};p=2
    while p*p<=n:
        while n%p==0:n//=p;d[p]=d.get(p,0)+1
        p+=1
    if n>1:d[n]=d.get(n,0)+1
    return d
def mu(n):
    v=list(facts(n).values())
    return 0 if any(e>1 for e in v) else (-1)**len(v)
def multiply(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
            for i in range(len(A))]
def kron(A,B):
    return [[a*b for a in arow for b in brow] for arow in A for brow in B]

gram_count=join_count=product_count=0
for gs in [(F(2,5),F(3,7)),(F(-2,5),F(2,7),F(5,13)),
           (F(1,4),F(-2,7),F(1,3),F(4,15))]:
    G=[[F(1)]];Inv=[[F(1)]]
    for t in gs:
        G=kron(G,[[F(1),t],[t,F(1)]])
        Inv=kron(Inv,[[1/(1-t*t),-t/(1-t*t)],[-t/(1-t*t),1/(1-t*t)]])
    I=multiply(G,Inv)
    assert all(v==int(i==j) for i,row in enumerate(I) for j,v in enumerate(row))
    assert Inv[0][-1]==prod(-t/(1-t*t) for t in gs)
    gram_count+=1

def lam(n,l):
    pval=[]
    for p,e in facts(n).items():
        t=F((p%5)-1,3)
        if l%p==0:
            pval.append(t**e)
        else:
            a,b=F(1),t
            for _ in range(1,e):a,b=b,t*b-a
            pval.append(b)
    return prod(pval)

# Check product and inverse identities including ramified arguments.
for l in (6,8,9,15,28):
    for A,k in product(range(1,31),range(1,24)):
        assert lam(A,l)*lam(k,l)==sum(lam(A*k//d**2,l) for d in ds(gcd(A,k))
                                       if gcd(d,l)==1)
        assert lam(A*k,l)==sum(mu(d)*lam(A//d,l)*lam(k//d,l)
                               for d in ds(gcd(A,k)) if gcd(d,l)==1)
        product_count+=1
    # v may share factors with both A and k, not just one of them.
    for A,n,k in [(36,30,50),(45,28,54),(63,50,48),(30,36,50),(52,39,108)]:
        for u in ds(gcd(n,36)):
            for v in ds(gcd(A*k,180)):
                va=gcd(v,A);vk=v//va
                assert k%vk==0 and gcd(vk,A//va)==1
                A1,n1,k1=A//va,n//u,k//vk
                ans=F(0)
                for d in ds(gcd(n1,A1*k1)):
                    if gcd(d,l)>1:continue
                    da=gcd(d,A1);d0=d//da
                    assert k1%d0==0
                    w=(n1//d)*(k1//d0)
                    assert A1*n1*k1//(d*d)==A1//da*w
                    for t in ds(gcd(A1//da,w)):
                        if gcd(t,l)==1:
                            ans+=mu(t)*lam(A1//(da*t),l)*lam(w//t,l)
                assert ans==lam(n1,l)*lam(A1*k1,l)
                join_count+=1

theta=F(7,64)
mx={}
corners=product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),
                map(F,(".5624",".5625")),map(F,("0",".0054")))
for z,s,q,b in corners:
    f=z+s-q;h=z+s+q-1
    for j in (2,3,4):
        e=2*s+q+f/2-2*z+3*b/2-j*(F(3,2)-theta)*s
        e+=max(F(0),F(1,2)-(4-j)*s)/2+max(F(0),f+b+h+(j-2)*s)/2
        e+=theta*max(F(0),b+4*s+2*z-1)
        mx[j]=max(mx.get(j,F(-3)),e)
assert [mx[j] for j in (2,3,4)]==[F(-327641,6400000),F(-279769,1280000),F(-214857,640000)]
print(gram_count,product_count,join_count,[str(mx[j]) for j in (2,3,4)])
