#!/usr/bin/env python3
"""Exact audit for the high-pass complete left-axis budgets and residue identities."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


# Tiny independent rectangles: rounded product extrema, not sampled centers.
for A,M,N in ((1000,30,20),(1000,40,25),(1400,32,25)):
    mu=F(1,40)
    gap=A*mu
    ds=F(M,80)
    du=F(N,80)
    eps=F(1,5)
    for i,j in product(range(80),repeat=2):
        lm,rm=M+i*ds,M+(i+1)*ds
        lu,ru=N+j*du,N+(j+1)*du
        if rm*ru>=A-3*gap and lm*lu<=A+3*gap:
            # Every pair in a touched rectangle is in a larger endpoint strip.
            assert lm*lu>=A-6*gap and rm*ru<=A+6*gap
            continue
        lm-=eps*ds; rm+=eps*ds
        lu-=eps*du; ru+=eps*du
        assert rm*ru<A-2*gap or lm*lu>A+2*gap
        # Physical translated cap is away from y=0 for every enlarged u:
        for U in (lu,(lu+ru)/2,ru):
            assert not (lm/M <= F(A,1)/(U*M) <= rm/M)
            for D in (F(1,3),F(1),F(5,2)):
                assert not (D*(lm/M-F(A,1)/(U*M)) <= 0
                            <=D*(rm/M-F(A,1)/(U*M)))


# CRT splitting throughout g | R, including y=0 (r=1).
gcd_cells=0
for u,R in product((3,5,7,11),range(2,28)):
    if gcd(u,R)>1:
        continue
    c=u*R
    by_g=Counter()
    images={}
    for x in range(c):
        if x%u==0:
            continue
        g=gcd(x,R)
        r=R//g
        X=x//g
        assert gcd(X,u*r)==1
        by_g[g]+=1
        images.setdefault(g,set()).add(X)
        for s in (1,2,3,4,5,7):
            if gcd(s,c)>1:
                continue
            assert (x*pow(s,-1,c)-g*X*pow(s,-1,u*r))%c==0
            gcd_cells+=1
    for g,count in by_g.items():
        r=R//g
        assert len(images[g])==count==sum(gcd(X,u*r)==1 for X in range(u*r))

# Reduced right L² count, including arbitrary right gcd before reduction.
l2_cells=0
for V,H,r in product((8,12,19),(2,3,5),range(2,17)):
    hs=[h for h in range(-H,H+1) if h]
    ss=[s for s in range(V,2*V+1) if gcd(s,r)==1]
    records=Counter(h*pow(s,-1,r)%r for s in ss for h in hs)
    full=r*sum(m*m for m in records.values())
    cap=0
    for s in ss:
        for h,k in product(hs,repeat=2):
            cap+=1+V*gcd(h,r)//r
    assert full<=r*cap
    l2_cells+=1

# Centered h-fold; zero remainders are not treated as nonzero in #573.
fold=0
for s,h in product(range(1,25),range(-90,91)):
    if h==0:
        continue
    m=(h+s//2)//s
    hp=h-m*s
    assert abs(hp)<=F(s,2) and h==m*s+hp
    for c in range(3,17):
        if gcd(s,c)==1:
            assert (h*pow(s,-1,c)-m-hp*pow(s,-1,c))%c==0
            fold+=1


labels=('small g base','small g volume','large g main','large g second',
        'large d main','large d second','z = 0, y nonzero','joint origin',
        'repeated right on z = 0','B² second term')
actual=[F(-10)]*len(labels)
t=F('.1265')
for q,n,p in product(map(F,('.5624','.5625')),
                     map(F,('.28995','.29005')),
                     map(F,('.262265','.26306'))):
    sigma,f=q-p,n-p
    h=2*q+f-1
    assert t<sigma-h and h+f<n and t>h-f
    for w in (F(0),f):
        start=h-(sigma+f)/2-2*w
        ratios=(F(0),t+sigma+h+2*w-2*n,
                sigma-h-t,sigma+w-2*n,
                -t,w+2*h-2*n-sigma,
                w+sigma-n,w+sigma-n-2*h,
                2*w+2*h-n,w+2*h-sigma)
        vals=[start+y/2 for y in ratios]
        actual=[max(x,y) for x,y in zip(actual,vals)]
expected=list(map(F,('-.011225','-.011515','-.00075','-.1511075',
                    '-.074475','-.2986075','-.0061325','-.15842',
                    '-.003465','-.0085575')))
assert actual==expected
print(f"19,200 exact rectangle tests; {gcd_cells} CRT gcd reductions; "
      f"{l2_cells} affine right L² counts; {fold} centered-fold checks")
print("16 correlated corners:", ", ".join(f"{n}={float(x):.7f}"
      for n,x in zip(labels,actual)))
