"""Exact corners and checks for the partial-conductor transfer."""
from itertools import product
from fractions import Fraction as F
from math import gcd, prod
from collections import Counter

types=[(1,1,0),(1,0,1),(1,0,0),(0,1,1),(0,1,0),(0,0,1),(0,0,0)]
bounds=[(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
        (".211499",".215501"),("0",".001965")]
rows=[]
vol=[]
for y,pi,eta,d,j in product(*[map(F,z) for z in bounds]):
    ell=d+j; s=pi+eta-ell; h=y+s+pi+eta-1; f=y-ell
    rho=eta-j; v=s-rho
    row=[]
    for U,V,P in types:
        q=U*y+V*v+P*rho
        D=y+s-q
        M=(0 if V or P else f) if U else f+max(0,ell-q)
        row.append(F(3,2)*h-y+(M-D)/2)
        # Minimal volume ratio is at B=D.
        vol.append(s+h+D-2*y)
    rows.append(row)
worst=list(map(max,zip(*rows)))
assert worst==list(map(F,["-.0334515","-.146040","-.1491265","-.1082755",
                        "-.139201","-.1769655","-.1769655"]))
assert min(vol)==F(".037497")
print("seven conductor gates and worst dominant-volume margin",list(map(float,worst)),float(min(vol)))

checked=0
for u,v0,p0,L,G in product((43,47,53),(59,61),(7,11),(4,9,13),(1,2)):
    c=u*v0*p0
    A=2
    actual=[]
    for l,g in product(range(1,L+1),range(G,2*G)):
        d=u-l*g
        if d<=0 or gcd(d*g,c)!=1:
            continue
        X=A*g*pow(d,-1,c)%c
        actual.append((l,g,X))
    for U,V,P in types:
        q=prod(p for p,on in ((u,U),(v0,V),(p0,P)) if on)
        freq=Counter(x%q for l,g,x in actual)
        cap=(1 if (V or P) else G) if U else G*(1+L//q)
        assert max(freq.values(),default=0)<=cap,(u,v0,p0,L,G,q)
        # A factor marked by b really must divide nonzero kappa.
        dstar=[p for p,on in ((u,U),(v0,V),(p0,P)) if not on]
        for kappa in (1,2,13,u*v0,120*u*v0*p0,-v0*p0):
            for selectors in product((0,1),repeat=len(dstar)):
                b=prod(p for p,on in zip(dstar,selectors) if on)
                if kappa%b==0:
                    assert gcd(b,q)==1 and kappa//b!=0
                checked+=1
print("projected sample multiplicity and marked nonzero divisors",checked)

