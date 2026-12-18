#!/usr/bin/env python3
from itertools import product
import cmath
M=1_000_000
corners=list(product((147645,147655),(27200,28250)))
rows=[(0,0,None,0,-300480),(1,13000,None,0,-156480),
      (1,0,458000,0,-116800),(1,0,None,1,-1150270),
      (0,0,None,1,-2958270)]
for i,x,v0,marked,want in rows:
    E=[]
    for s,g in corners:
        k=3*s
        v=g+(2+i)*s if v0 is None else v0
        q=(5+i)*s
        d=(5+i)*s+g-k-v
        assert 4*x+2*d-2*(q-k)-(2*q-M)<0
        base=64*(6*s-M-d)-128*x
        assert base<0
        E.append(base+7*M+32*max(0,2*v-q)-marked*18*s)
    assert max(E)==want,(i,x,v0,marked,max(E),want)
    print(i,x,v0,marked,max(E))
def e(t,q): return cmath.exp(2j*cmath.pi*(t%q)/q)
def kl(a,b,q):
    return sum(e(a*x+b*pow(x,-1,q),q) for x in range(1,q))
for r,s in [(7,11),(11,13),(17,11)]:
    c=r*s
    w={h:(h%7-3) for h in range(-2*s,2*s+1) if h}
    B=[sum(z*(s-1 if h%s==0 else -1) for h,z in w.items() if h%r==u)
       for u in range(r)]
    val=[]
    sr=pow(s,-1,r)
    for xi in range(0,c,s):
        direct=sum(z*kl(xi*sr,h*sr,r)*(s-1 if h%s==0 else -1)
                   for h,z in w.items())
        byproj=sum(e(xi*sr*x,r)*sum(y*e(u*sr*pow(x,-1,r),r)
                                  for u,y in enumerate(B)) for x in range(1,r))
        assert abs(direct-byproj)<1e-8
        val.append(abs(direct)**2)
    assert sum(val)<=r*r*sum(x*x for x in B)+1e-7
print("Signed projected period and all native principal endpoints.")
