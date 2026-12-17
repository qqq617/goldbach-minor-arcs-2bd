from fractions import Fraction as F
from itertools import product
from random import Random

rng=Random(478233)
local=proj=orb=0

def c(u,x,p):
    return int(0<x<p)*(int(x==u%p)-F(1,p))

def D(u,x,p):
    return int(x==u%p)-F(1,p+1)

def Ax(x,p):
    return int(x==0 or x==p)-F(2,p+1)

def T(g,x,p):
    a,b,c,d=g
    n,m=((a,c) if x==p else (a*x+b,c*x+d))
    return n*pow(m,-1,p)%p if m%p else p

for p,q in ((3,5),(5,7),(7,11),(11,13)):
    M=p*q
    residues=range(M)
    P=range(p+1); Q=range(q+1)
    w=[F(1)+F(2*(u%p)-(p-1),p)*F(2*(u%q)-(q-1),q) for u in residues]
    W=sum(w)
    for i in range(p):
        assert sum(w[u] for u in residues if u%p==i)==W/p
    for j in range(q):
        assert sum(w[u] for u in residues if u%q==j)==W/q
    for ell in (p,q):
        for u,x in product(range(-ell,2*ell),range(ell+1)):
            csum=F(1,ell)-int(u%ell==0)
            assert sum(c(u,y,ell) for y in range(ell+1))==csum
            assert c(u,x,ell)-csum/(ell+1)==int(u%ell!=0)*D(u,x,ell)+Ax(x,ell)/ell
            local+=1
    tbl={(x,y):sum(w[u]*c(u,x,p)*c(u,y,q) for u in residues) for x,y in product(P,Q)}
    both=sum(tbl.values())/((p+1)*(q+1))
    assert both==(w[0]-W/M)/((p+1)*(q+1))
    for x,y in product(P,Q):
        R=sum(tbl[xx,y] for xx in P)/(p+1)
        S=sum(tbl[x,yy] for yy in Q)/(q+1)
        assert S==-sum(w[u]*c(u,x,p) for u in residues if u%q==0)/(q+1)
        assert R==-sum(w[u]*c(u,y,q) for u in residues if u%p==0)/(p+1)
        rhs=sum(w[u]*D(u,x,p)*D(u,y,q) for u in residues if u%p and u%q)-W/M*Ax(x,p)*Ax(y,q)
        assert tbl[x,y]-R-S+both==rhs
        proj+=1
    full={(x,y):sum(w[u]*D(u,x,p)*D(u,y,q) for u in residues) for x,y in product(P,Q)}
    for _ in range(5):
        g=tuple(rng.randrange(M) for f in range(4))
        while any((g[0]*g[3]-g[1]*g[2])%ell==0 for ell in (p,q)):
            g=tuple(rng.randrange(M) for f in range(4))
        lhs=sum(full[x,y]*full[T(g,x,p),T(g,y,q)] for x,y in product(P,Q))
        rhs=sum(w[u]*w[v]*(int(T(g,u%p,p)==v%p)-F(1,p+1))*
                          (int(T(g,u%q,q)==v%q)-F(1,q+1)) for u,v in product(residues,residues))
        assert lhs==rhs
        for ell in (p,q):
            ep=int(g[2]%ell!=0)
            assert sum(w[u]*w[v] for u,v in product(residues,residues) if T(g,u%ell,ell)==v%ell)==W**2/ell*(1-F(ep,ell))
        orb+=1
    budget=F(1492,10**6)-F(147645,2*10**6)
assert budget==F(-144661,2*10**6)
print(local,proj,orb,budget)
