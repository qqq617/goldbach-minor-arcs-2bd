"""Exact CRT conjugation and 47.18 paired sixth-cycle exponent budget."""
from itertools import product
from fractions import Fraction as F
from collections import defaultdict
from math import gcd, lcm
from random import Random

rng = Random(471861)
conjugates = matches = 0

def ycoords(d, st, A):
    s,t=st
    q=d*s*t
    coords={}
    # Direct small-window CRT without looping over all q.
    for ys,yt in product(range(-(d*s)//7,(d*s)//7+1),
                         range(-(d*t)//7,(d*t)//7+1)):
        if (ys-yt)%d or gcd(ys,d*s)>1 or gcd(yt,d*t)>1: continue
        Y=(ys+d*s*(((yt-ys)//d*pow(s,-1,t))%t))%q
        x=A*pow(Y,-1,q)%q
        assert x not in coords
        assert (A*pow(x,-1,q)-ys)%(d*s)==0
        assert (A*pow(x,-1,q)-yt)%(d*t)==0
        if rng.randrange(8)==0: # extra arbitrary tagged support trim
            coords[x]=(ys,yt)
    return coords

for d,A,first,second in [
    (23,29,(2*3,5*7),(11*13,17*19)),
    (23,29,(2*3,5*7),(2*13,17*19)),
    (23,29,(2*3,5*7),(2*13,5*19)),
    (23,29,(2*3,5*7),(2*13,5*7)), # algebra check only; long overlap not paid
]:
    Q,P=first[0]*first[1],second[0]*second[1]
    q,p=d*Q,d*P
    L=lcm(q,p)
    a,b=L//q,L//p
    G=gcd(Q,P)
    cq,cp=ycoords(d,first,A), ycoords(d,second,A)
    xs,xps=list(cq),list(cp)
    rng.shuffle(xs)
    rng.shuffle(xps)
    xs,xps=xs[:120],xps[:120]
    table={}
    for tag,(left,right,al,ar) in enumerate([(xs,xps,a,b),(xps,xs,b,a)]):
        co=defaultdict(complex)
        for x,xp in product(left,right):
            j=(ar*xp-al*x)%L
            assert j and gcd(j,(Q//G)*(P//G))==1
            Y=A*pow(x,-1, (p,q)[tag^1])%(p,q)[tag^1]
            Yp=A*pow(xp,-1, (q,p)[tag^1])%(q,p)[tag^1]
            assert (j*Y*Yp+A*(al*Yp-ar*Y))%(d*G)==0
            q0,p0=(Q,P) if not tag else (P,Q)
            assert (j*Y+A*al)%(q0//G)==0
            assert (j*Yp-A*ar)%(p0//G)==0
            # Both original tagged hats are arbitrary Gaussian integers.
            w=lambda x: complex((x*x)%7-3,x%5-2)
            co[j]+=w(x)*w(xp).conjugate()
            matches+=1
        if not tag: table=co
        else:
            assert set(co)=={(-j)%L for j in table}
            for j,c in table.items():
                assert co[(-j)%L]==c.conjugate()
                conjugates+=1
print("CRT incidences",matches,"conjugate bins",conjugates)

corners=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in
    [(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
     (".211499",".215501"),("0",".001965")]]):
    s=pi+eta-d-j
    h=y+s+pi+eta-1
    h0=h-F(".005")
    f=y-d-j
    rho=eta-j
    v=s-rho
    B=s-h0
    T=y+s-f
    corners.append({
        "paired normalized sixth":f/2+2*h-7*s/6+F(".010")+h0/12,
        "same q self / main":2*h0-T,
        "same q one zero / main":2*h0-y-s,
        "same q both zero / main":4*h0-y-2*s,
        "one hat Weil / main":(y+s)/2-(T-h0),
        "remaining factor d / long":y-v,
        "g_i / B":rho-B,
        "D_i / d":rho-h0,
        "d / H0^2":y-2*h0,
        "T/(NS)":-f,
        "inner-prime A trim (short)":-rho,
        "inner-prime A trim (long)":h-s,
    })
for k in corners[0]:
    m=max(c[k] for c in corners)
    assert m<0,(k,m)
    print(k,m,f"{float(m):.9f}")
assert max(c["paired normalized sixth"] for c in corners)==F(-24388,12000000)

