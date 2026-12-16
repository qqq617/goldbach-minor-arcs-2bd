"""Finite identities and independent corners for the centered long-overlap cut."""
from itertools import product
from fractions import Fraction as F
from math import gcd
from random import Random

# Exact CRT Parseval collision criterion after own-prime deletion.
nr=0
for u,r in product((19,23,29),(31*7,37*7,41*7)):
    c=u*r
    denoms=[v*p for v,p in product((13,17),(3,5)) if gcd(v*p,c)==1]
    labels=[(a,s) for s in denoms for a in range(-9,10) if a and gcd(a,s)==1]
    assert 18*max(denoms)<c
    freq=[a*pow(s,-1,c)%c for a,s in labels]
    assert len(set(freq))==len(freq)
    nr+=len(labels)
assert 3*pow(13*3,-1,19*31*7)%(19*31*7)==5*pow(13*5,-1,19*31*7)%(19*31*7)
print("primitive CRT labels",nr)

# Real-valued exact test suffices to check order of averaging and pair-mask.
rng=Random(4718)
def unit_center(a):
    m=sum(a)/len(a)
    return [z-m for z in a]

n=0
for u,colors in product((7,11),(2,3)):
    ys=[(r,y) for r in (13,17) for y in range(1,r)]
    omega=[F(19,r) for r,y in ys]
    vs=list(product(range(colors),repeat=4))
    # Each of these v-slots sums arbitrary labels p, with no equal-p mask.
    a=[[[[sum(rng.randint(-3,3) for p in range(2))
          for z in ys] for x in range(u-1)] for v in range(colors)] for i in range(4)]
    b={v:unit_center([sum(w*a[0][v[0]][x][iz]*a[1][v[1]][x][iz]*
        a[2][v[2]][x][iz]*a[3][v[3]][x][iz] for iz,w in enumerate(omega))
        for x in range(u-1)]) for v in vs}
    for J in range(16):
        groups={}
        for v in vs:
            key=tuple(v[i] for i in range(4) if J>>i&1)
            g=groups.setdefault(key,[F(0) for _ in range(u-1)])
            for x,z in enumerate(b[v]): g[x]+=z
        E=sum(z*z for g in groups.values() for z in g)
        pair=sum(sum(a1*a2 for a1,a2 in zip(b[v],b[w]))
                 for v,w in product(vs,repeat=2)
                 if all(not(J>>i&1) or v[i]==w[i] for i in range(4)))
        assert E==pair
        if J==0: base=E
        elif J==1:
            first=[sum(w*sum(a[0][v][x][iz]**2 for v in range(colors))*
                        sum(a[1][v][x][iz] for v in range(colors))**2
                        for iz,w in enumerate(omega)) for x in range(u-1)]
            D=[sum(w*(sum(a[2][v][x][iz] for v in range(colors))*
                        sum(a[3][v][x][iz] for v in range(colors)))**2
                        for iz,w in enumerate(omega)) for x in range(u-1)]
            assert E<=sum(a1*a2 for a1,a2 in zip(first,D))
        n+=1
    D=[F(rng.randint(0,29),7) for x in range(u-1)]
    J=[F(rng.randint(0,103),11) for x in range(u-1)]
    assert sum(d*j for d,j in zip(D,J))==sum(d*j for d,j in zip(D,unit_center(J)))+sum(D)*sum(J)/(u-1)
print("centered profile/cross tests",n)

corners=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in
    [(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
     (".211499",".215501"),("0",".001965")]]):
    s=pi+eta-d-j; v=pi-d; rho=eta-j
    h=y+s+pi+eta-1; f=y-d-j
    corners.append(dict(natural=4*h-2*s-f,same_r=2*h-s-f,
      full_m4_volume=3*s+h-2*(y+s),crt_no_wrap=h-y,
      own_long_automatic=h-v,short_below_cap=rho-h))
for name in corners[0]:
    q=max(c[name] for c in corners)
    assert q<0
    print(name,q,float(q))
assert max(c["natural"] for c in corners)==F("-.047700")
assert max(c["same_r"] for c in corners)==F("-.051689")

