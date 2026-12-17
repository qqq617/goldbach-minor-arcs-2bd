"""Exact CRT transposition and centering for the top Fejer row."""
from itertools import product
from random import Random

rng=Random(478585)
tests=0
for u,r in ((11,17),(13,19),(17,23),(19,29),(23,31)):
    c=u*r
    for h in (*range(-4,0),*range(1,5)):
        v=[0]*c
        for _ in range(150):
            q=rng.choice((37,41,43))*rng.choice((47,53))
            k=rng.randrange(-5*c,5*c)
            v[(k*pow(q,-1,c))%c]+=rng.randrange(-7,8)
        Ezero=sum(v)
        for b in range(u):
            # Fourier inversion as the formal sum of c-th roots.
            pol=[0]*c
            for m,coef in enumerate(v):
                for X in range(c):
                    pol[((m-r*b)*X)%c]+=coef
            assert len(set(pol[1:]))==1 and pol[0]-pol[1]==c*v[r*b]
            pol[0]-=Ezero                  # remove X=0 only
            assert pol[0]-pol[1]==c*v[r*b]-Ezero
        summed=[0]*u; zero=[0]*u
        for x in range(1,u):
            g=2*h*pow(x,-1,u)
            zero[g%u]+=1
            for b in range(u):
                summed[(g+b*x)%u]+=1
        assert summed==[u-1]*u and zero==[0]+[1]*(u-1)
        tests+=1

sparse=[]; bzero=[]; raw=[]
for n,p,e,j in product((264738,264748),(499174,499184),(60764,60774),(147645,147655)):
    s=p-j; f=n-e-j; g=2*(p+e)+f-10**6
    sparse.append(max(89000-n,89000+2*s-3*n))
    bzero.append(max(-n,s-2*n))
    raw.append(2*g-s)
assert max(sparse)==-2136 and max(bzero)==-177937 and max(raw)==951
assert max(sparse)+2*max(raw)==-234
print("exact centered CRT and Kloosterman mean checks",tests,"and sixteen exponent corners")
