from fractions import Fraction as F
from itertools import product, permutations
from math import gcd, lcm

P, theta, cut = F(".018"), F(7,64), F(".081")
frame = tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005", ".25995 .26005", ".199815 .20006",
    ".49995 .50000", ".06245 .06250"))
rows = {}
for x,y,d,pi,e in product(*frame):
    n=x+y; c=n+d; v=pi-d; f=c-pi-e; h=c+pi+e-1
    k=v+3*d-n; a=h+2*d-e
    b=P/2+e/2+h+d+(v+f)/2-3*n/2
    vals={"ordinary-fixed-index":F(1,2)-4*d,
          "IE-product-floor":k+a-5*d,
          "IE-original-n":b-d,
          "mean-constant":b,
          "mean-product":b+(a-k)/2+cut*theta,
          "aliases-j":f-P-d,
          "effective-untwisted-U":-(4*d-k)}
    assert k+a-5*d == 2*pi-1
    for label,number in vals.items():
        rows[label]=max(rows.get(label,number),number)
assert rows["IE-product-floor"]==0
assert all(n<=0 for n in rows.values())
for label,n in rows.items():
    print(f"{label}: {float(n):.12f} [{n}]")

sel=classes=means=unit_ie=0
for p,p1,r,r1 in permutations((5,7,11,13)):
    for b in (p,p1,r,r1):
        M=(p*p1)//b if b in (p,p1) else p*p1
        R=r*r1 if b in (p,p1) else (r*r1)//b
        ef=2
        L=p*p1*r*r1
        omega=(ef*pow(R,-1,M))%M
        for kappa in range(-15,16):
            c=[0]*M
            for ell in range(-20,21):
                before=(b*kappa*ef+ell*r*r1)%(p*p1)==0
                if b in (p,p1):
                    right=ell%b==0 and (ell//b+omega*kappa)%M==0
                    if ell%b==0:
                        c[(ell//b)%M]+=1
                else:
                    right=(ell+omega*kappa)%M==0
                    c[ell%M]+=1
                assert before==right
                sel+=1
            assert M*c[(-omega*kappa)%M]-sum(c) == sum(
                c[z]*(M*int((z+omega*kappa)%M==0)-1) for z in range(M))
            means+=1
            for q in (p,p1,r,r1):
                assert ((q*kappa)%q==0)
            for S in product((0,1),repeat=4):
                w=1
                for bit,q in zip(S,(p,p1,r,r1)):
                    if bit:
                        w*=q
                unit_ie += (-1)**sum(S)*(kappa%w==0)
            assert unit_ie==int(gcd(kappa,L)==1)
            unit_ie=0
            classes+=1
print("selector cells, additive means, squarefree unit IEs:",sel,means,classes)
