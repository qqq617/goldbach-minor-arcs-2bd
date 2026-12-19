from fractions import Fraction as F
from math import gcd,lcm
from itertools import product
from collections import Counter
def mu(n):
 if n==1:return 1
 ret=1;p=2
 while p*p<=n:
  if n%p==0:
   n//=p;ret=-ret
   if n%p==0:return 0
  p+=1
 return -ret if n>1 else ret
def ch(f,x):
 x%=f
 if f==1:return 1
 if gcd(x,f)>1:return 0
 if f==4:return 1 if x==1 else -1
 if f==8:return 1 if x in (1,7) else -1
 return 1 if x in {a*a%f for a in range(1,f)} else -1
ct=Counter()
for f,h in product((1,3,4,5,7,8),(1,2,3,4,6,9)):
 d=f*h
 tau=[(r,ch(f,r)) for r in range(f)]
 for n in range(-2*d,2*d+1):
  lhs=[0]*d;rhs=[0]*d
  for u in range(d):
   if gcd(u,d)==1:lhs[n*u%d]+=ch(f,u)
  for b in range(1,d+1):
   if d%b or gcd(b,f)>1 or not mu(b):continue
   g=d//(b*f)
   if n%g:continue
   c=mu(b)*ch(f,b)*g*ch(f,n//g)
   for r,t in tau:rhs[(r*(d//f))%d]+=c*t
  # Direct block formula; Legendre/quadratic primitive Gauss at nonunit is 0 modulo roots.
  check=[0]*d
  for b in range(1,d+1):
   if d%b or gcd(b,f)>1 or not mu(b):continue
   g=d//(b*f)
   if n%g:continue
   for r,t in tau:check[(r*(n//g)*(d//f))%d]+=mu(b)*ch(f,b)*g*t
  # Primitive Gauss identity as cyclotomic remainder in a common formal root.
  # Reduce via the cyclotomic polynomial computed by exact monic division.
  def div(a,b):
   a=a[:];q=[0]*max(0,len(a)-len(b)+1)
   while len(a)>=len(b):
    t=a[-1];j=len(a)-len(b);q[j]=t
    for k,c0 in enumerate(b):a[j+k]-=t*c0
    a.pop()
   return q,a
  phi={1:[-1,1]}
  for k in range(2,d+1):
   poly=[-1]+[0]*(k-1)+[1]
   for u in range(1,k):
    if k%u==0:
     poly,rem=div(poly,phi[u]);assert not any(rem)
   phi[k]=poly
  assert not any(div([a-b for a,b in zip(lhs,check)],phi[d])[1])
  assert not any(div([a-b for a,b in zip(lhs,rhs)],phi[d])[1])
  ct['gauss']+=1
 for a,nu,xi in product(range(1,d+1),(-5,-1,1,3),(-19,0,2,17)):
  if d%a:continue
  assert (nu*xi)%a==0 if xi%(a//gcd(a,nu))==0 else (nu*xi)%a!=0
  ct['progression']+=1
assert 3*F('.1715')/4+F('.300185')-F('.289900')-F('.289950')/2==F('-.006065')
assert F('.1130')/2+F('.300185')-F('.289900')-F('.289950')/4==F('-.0057025')
# Non-real primitive inducing characters verify the conjugation convention.
def monic_div(a,b):
 a=a[:];q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b):
  t=a[-1];j=len(a)-len(b);q[j]=t
  for k,c in enumerate(b):a[j+k]-=t*c
  a.pop()
 return q,a
def cyc(M):
 C={1:[-1,1]}
 for j in range(2,M+1):
  v=[-1]+[0]*(j-1)+[1]
  for k in range(1,j):
   if j%k==0:
    v,r=monic_div(v,C[k]);assert not any(r)
  C[j]=v
 return C[M]
for f,gen in ((5,2),(7,3),(11,2)):
 logs={pow(gen,i,f):i for i in range(f-1)}
 assert len(logs)==f-1
 for h in (1,2,4,6):
  d=f*h; M=lcm(d,f-1); P=cyc(M); s=M//(f-1)
  for n in range(-d,d+1):
   a=[0]*M;b=[0]*M
   for u in range(d):
    if gcd(d,u)==1:
     a[(M//d*n*u-s*logs[u%f])%M]+=1
   for j in range(1,d+1):
    if d%j or gcd(j,f)>1 or not mu(j):continue
    g=d//(j*f)
    if n%g or gcd(n//g,f)>1:continue
    gphase=s*(logs[n//g%f]-logs[j%f])
    for r in range(1,f):
     b[(gphase+(M//f)*r-s*logs[r])%M]+=mu(j)*g
   assert not any(monic_div([i-j for i,j in zip(a,b)],P)[1]);ct['nonreal_gauss']+=1
# A common divisor progression is an exact permutation of the p-line.
for p,a,B,z in product((13,17,19),(1,2,3,4,6,8,9),(1,3,5),(1,2,7)):
 if gcd(a,p)>1:continue
 D=(-3,-1,1,2,4); c={B*z*d%p:F(d*d-3,p) for d in D}
 t=sum(c.values())
 y=[F(0) if i==0 else c.get(i,0)-t/(p-1) for i in range(p)]
 j=[y[a*i%p] for i in range(p)]
 assert sum(j)==0 and sum(x*x for x in y)==sum(x*x for x in j);ct['omega_unit_dilations']+=1
print(dict(ct))