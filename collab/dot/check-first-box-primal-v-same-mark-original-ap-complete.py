from fractions import Fraction as F
from itertools import product
from math import gcd

FRAME = tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005", ".25995 .26005", ".199815 .20006",
    ".49995 .50000", ".06245 .06250"))
a, th, cut = F(".018"), F(7,64), F(".153")
rows={}
def record(k,v): rows[k]=max(rows.get(k,v),v)
for x,y,d,pi,e in product(*FRAME):
    n=x+y;c=n+d;B=pi+e-d;f=n-B;h=c+pi+e-1
    g=f-a; K=B+3*d-n; Y=h+2*d
    b=a/2+h+d+(B+f)/2-3*n/2
    assert 1+K+Y-2*B-7*d==0
    vals={
      "zero-carrier-one":a+B+g+h-2*n-d,
      "zero-carrier-two":a+B+g+2*h-2*n-2*d,
      "same-right-unit-overlap":-d,
      "physical-J>D":h-d,
      "complete-k0":a+g+2*h-n-4*d,
      "complete-pp":a+g+2*h+3*B/2-2*n-d,
      "complete-pr":a+2*h+3*B/2-2*n-d,
      "complete-rr":a+2*h+B/2-n-d,
      "holo-continuous":b,
      "proper-old-b2":b+th-d/2,
      "K-below-level":K-4*d,
      "Y-below-D3":Y-3*d,
      "first-low-dyad":(2*d-K)*(F(1,2)-th)+g*th,
      "second-low-dyad":-h/2+2*d*th,
      "raised-2-floor":K+Y-6*d,
      "raised-1-floor":K+Y-5*d,
      "squarefree-low-K-constant":b+(2*d-K)*(F(1,2)-th)+g*th,
      "squarefree-low-K-length":b+(2*d-K)*(F(1,2)-th)+h/2,
      "squarefree-low-Y-constant":b-h/2+2*d*th,
      "squarefree-low-Y-length":b+h*(th-F(1,2))+(K-2*d)/2,
      "squarefree-low-product":b+(K+Y-4*d)/2-(1-th)*cut,
      "squarefree-mean-later":b+(Y-K)/2+th*cut,
      "no-axis-absolute":a+2*h+3*B/2+2*d-2*n,
    }
    for key,value in vals.items(): record(key,value)
assert all(value<0 for key,value in rows.items() if key not in ("raised-1-floor","no-axis-absolute"))
for key,value in rows.items(): print(f"{key}: {float(value):.12f} [{value}]")

# On the full AP change, y0 is a residue only, allowed nonunit at u.
# Check that both finite right roots and actual real y0 factors give the paired phase.
P,R,P1,R1=5,7,11,13
q1,q2=P*R,P1*R1
W=q1*q2
U=R*R1; V=P*P1
phase=nonunitA=0
for u in (3,4,8,9):
  for v,g,A in product(range(100,110),range(1,4),range(16,25)):
    w=v-2*u*g
    if min(w,v)<=0 or gcd(v,u*U)>1 or gcd(w,V)>1 or gcd(A,W)>1: continue
    y0=A*pow(v,-1,u)%u
    b=[]
    for p,r in ((P,R),(P1,R1)):
      rp=(A*pow(w,-1,p)-y0)*pow(u,-1,p)%p
      rr=(A*pow(v,-1,r)-y0)*pow(u,-1,r)%r
      b.append((rp*r*pow(r,-1,p)+rr*p*pow(p,-1,r))%(p*r))
    for h1,h2 in product((-4,-2,1,4),repeat=2):
      n=h1*q2-h2*q1
      assert n and gcd(n,W)==1
      original=F(-h1*b[0],q1)+F(h2*b[1],q2)-F(n*y0,u*W)
      phased=F(-A*n*pow(v*V,-1,u*U),u*U)+F(-A*n*pow(u*U*w,-1,V),V)
      assert (original-phased).denominator==1
      phase+=1
      nonunitA+=gcd(A,u)>1
    for kd,ld in product(range(-4,5),repeat=2):
      for vv,ww in ((1,4),(6,9)):
       gg=(vv-ww)*pow(2*u,-1,V)%V
       lhs=F(kd*pow(u*U,-1,V)*vv+ld*gg,V)
       rhs=F((kd*pow(u*U,-1,V)+ld*pow(2*u,-1,V))*vv-ld*pow(2*u,-1,V)*ww,V)
       assert (lhs-rhs).denominator==1
       assert ((kd*pow(u*U,-1,V)+ld*pow(2*u,-1,V))%V==0) == ((2*kd+ld*U)%V==0)
print("32 corners; full AP phase cells:",phase,"including nonunit (A,u):",nonunitA)
