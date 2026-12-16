from fractions import Fraction as F
from itertools import product, combinations
from math import gcd
from random import Random

u,v,p,S=11,19,3,57
r=v*p
c=u*r
n=bad=0
for s,t in product(range(S,2*S),repeat=2):
    if gcd(s,t)!=1 or gcd(s*t,c)!=1: continue
    su=t*pow(s,-1,u)%u
    sr=t*pow(s,-1,r)%r
    for a,b in product(range(-5,6),repeat=2):
        if not a or (a*t-b*s)%u: continue
        assert a%u and b%u and b*pow(a,-1,u)%u==su
        for A,B in product(range(-9,10),repeat=2):
            if not A or (A*t-B*s)%r: continue
            assert A%v and B%v and (A%p==0)==(B%p==0)
            if A%p:
                rho=r
                rr=B*pow(A,-1,r)%r
            else:
                rho=v
                rr=B*pow(A,-1,v)%v
                bad+=1
            assert rr==sr%rho
            crt=(su+u*((rr-su)*pow(u,-1,rho)%rho))%(u*rho)
            assert crt==t*pow(s,-1,u*rho)%(u*rho)
            n+=1
assert bad>0
print('joint slopes including short-prime-multiple kernel:',n,bad)

rng=Random(4718)
A=[[[complex(rng.randrange(-3,4),rng.randrange(-3,4)) for _ in range(4)] for _ in range(3)] for _ in range(4)]
def adj(X): return [[x.conjugate() for x in row] for row in zip(*X)]
def mul(X,Y): return [[sum(a*b for a,b in zip(row,col)) for col in zip(*Y)] for row in X]
def add(lst): return [[sum(X[i][j] for X in lst) for j in range(len(lst[0][0]))] for i in range(len(lst[0]))]
def tr(X): return sum(row[i] for i,row in enumerate(X))
def rect(X,Y,Z,W): return tr(mul(mul(X,adj(Y)),mul(Z,adj(W))))
M=add(A)
L=add([mul(X,adj(X)) for X in A])
R=add([mul(adj(X),X) for X in A])
T=list(product(range(4),repeat=4))
def val(I): return rect(*(A[i] for i in I))
def sel(pred): return sum(val(I) for I in T if pred(*I))
assert sum(map(val,T))==rect(M,M,M,M)
assert sel(lambda i,j,k,l:i==j)==tr(mul(L,mul(M,adj(M))))
assert sel(lambda i,j,k,l:j==k)==tr(mul(R,mul(adj(M),M)))
assert sel(lambda i,j,k,l:i==k)==sum(rect(X,M,X,M) for X in A)
assert sel(lambda i,j,k,l:i==j and k==l)==tr(mul(L,L))
assert sel(lambda i,j,k,l:i==l and j==k)==tr(mul(R,R))
assert sel(lambda i,j,k,l:i==k and j==l)==sum(rect(X,Y,X,Y) for X,Y in product(A,repeat=2))
assert sel(lambda i,j,k,l:i==j==k)==sum(rect(X,X,X,M) for X in A)
assert sel(lambda i,j,k,l:i==j==k==l)==sum(rect(X,X,X,X) for X in A)
edges=list(combinations(range(4),2))
assert sum((-1)**len(J)*sum(val(I) for I in T if all(I[a]==I[b] for a,b in J)) for k in range(7) for J in combinations(edges,k))==sel(lambda *I:len(set(I))==4)
print('rectangle contractions and six-edge inclusion-exclusion audited')

bounds=[('.266975','.267177'),('.498325','.498527'),('.061649','.061851'),('.211499','.215501'),('0','.001965')]
vals=[]
for y,pi,eta,d,j in product(*[map(F,z) for z in bounds]):
    s=pi+eta-d-j;h=y+s+pi+eta-1;f=y-d-j;m=2*h-s;v=pi-d
    vals.append((s-y,2*h-y,v-s/2,h-y,2*m+max(0,m)-f,m/2+max(0,m)/4-f/4))
assert list(map(min,zip(*vals)))[:3]==list(map(F,['.075331','.071939','.1104865']))
assert list(map(max,zip(*vals)))[3:]==list(map(F,['-.090743','-.043711','-.01092775']))
print('exact independent geometry and trace margins checked')
