#!/usr/bin/env python3
from math import gcd
from random import Random
from fractions import Fraction as F
from itertools import product
R=Random(478); ct=0; marks={p:0 for p in ('r','s','rp','t')}
for _ in range(7000):
 r,s,rp,t=R.sample((3,5,7,11,13,17,19,23),4); p=r*s;Po=r*rp;D=s*rp
 f=R.choice((1,r,t,r*t,r*r*t,t*t,r*t*29,29))
 if gcd(f,D)>1:continue
 C=r*t*f; delta,b,A=R.sample((29,31,37,41,43),3)
 g=R.randrange(1,min(r,rp,t));u=R.choice([j for j in range(1,p) if gcd(j,p)==1]); sig=R.choice((-1,1))
 z=R.randrange(1,C)
 if gcd(z,C)>1:continue
 H=(s*A*pow(D,-1,C)*pow(z,-1,C)-t*f*b*pow(delta*u,-1,p))%(C*s)+R.randrange(-2,3)*C*s
 K=(rp*z-sig*t*f*pow(g,-1,Po))%(C*rp)+R.randrange(-2,3)*C*rp
 assert (H*K-A)%(t*f)==0;kap=(H*K-A)//(t*f)
 assert H%t and K%t and H%s and K%rp
 rt=[a for a in range(r) if (delta*a*(g*kap+sig*H)+b*(g*K+sig*t*f))%r==0];assert len(rt)==1
 st=[a for a in range(s) if (delta*a*H+t*f*b)%s==0];assert len(st)==1
 gg=[a for a in range(rp) if (a*K+sig*t*f)%rp==0];assert len(gg)==1
 for lab,q in [('r',r),('s',s),('rp',rp),('t',t)]:
  if any(v%q==0 for v in (f,kap,H,K)):marks[lab]+=1
 ct+=1
assert ct==5382 and marks=={'r':3607,'s':1411,'rp':1413,'t':3605}
print('exact unit-carrier branches:',ct,marks)
P=10**6
B=(146161,147033,147325,499179,60769,147650)
rows=[]
for e in product((-5,5),repeat=6):
 a,b,c,pi,eta,s=[F(i+j,P) for i,j in zip(B,e)]
 nu=a+b+c; h=nu+pi+eta+s-1; fg=nu-pi-eta+s
 F2=nu+s-h+F(1500,P)
 rows.append((fg-F(1000,P),F2+2*s-1,F2+s-1))
assert min(x[0] for x in rows)==F(27191,P)
assert max(x[1] for x in rows)==-F(263128,P)
assert max(x[2] for x in rows)==-F(410783,P)
print('exact g saving and zero margins')
