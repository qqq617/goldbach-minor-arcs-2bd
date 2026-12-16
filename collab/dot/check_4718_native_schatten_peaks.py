"""Checks for same-c peak/long combined Schatten mask (no analytic premises tested)."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd
import numpy as np

u,v0,p0=13,17,5
r=v0*p0;c=u*r
vs=(19,23,29)
ps=(2,3,5,7)
B=2*c
Xlist=[x for x in range(1,c) if gcd(x,c)==1][:18]
def short(p,n): return int(n%p==0)-F(1,p)
cases=0
for x in Xlist:
    nn=[x+c*k for k in range(-2,3) if abs(x+c*k)<B]
    active={n:[v for v in vs if n%v==0] for n in nn}
    for v in vs:
        assert sum(v in active[n] for n in nn)<=1
    # Restoring the missing short label is an inactive background on true units.
    for n in nn:
        assert short(p0,n)==-F(1,p0)
        for v,w,p,q in product(vs,vs,ps,ps):
            if not (n%v==0==n%w):continue
            W=0
            for t,s in product((0,1),repeat=2):
                D=np.unique(([v,w]+([p] if t else [])+([q] if s else []))).prod()
                assert (n%D==0)==((not t or n%p==0) and (not s or n%q==0))
                W+=(F(1) if t else -F(1,p))*(F(1) if s else -F(1,q))*int(n%D==0)
            assert W==short(p,n)*short(q,n)
            if p==q:
                assert W==(1-F(2,p))*int(n%p==0)+F(1,p*p)
            cases+=1
assert cases>0
print("active repeated-prime D types; inactive outer-short restoration; internal long=>peak",cases)

# Simple moving atom. A long mark is on the column side while n is in the row.
rng=np.random.default_rng(471855)
nx,ny,nv=3,4,3
H=8;L=2
ns=list(range(nx*ny*L))
xy={n:(n//(ny*L),(n//L)%ny) for n in ns}
val=rng.integers(-2,3,(len(ns),nv))+1j*rng.integers(-2,3,(len(ns),nv))
free=rng.integers(-3,4,(nx,ny))+1j*rng.integers(-3,4,(nx,ny))
A=np.zeros((nx*len(ns),ny*nv),complex)
for n,x,y,v in product(ns,range(nx),range(ny),range(nv)):
    if xy[n]==(x,y):
        A[x*len(ns)+n,y*nv+v]=val[n,v]*np.conj(free[x,y]-val[n].sum())
G=A.conj().T@A
for i,j in product(range(ny*nv),repeat=2):
    if i//nv!=j//nv:assert G[i,j]==0
q4=(abs(G)**2).sum()
bd=0
for y in range(ny):
    block=A[:,y*nv:(y+1)*nv]
    bd+=((abs(block)**2).sum())**2
assert q4<=bd+1e-9
print("mixed peak/long realignment: exact opposite-coordinate blocks and Frobenius envelope")

# Multiplicative convolution with a unit character, including nonunits in quotient support.
def char(x):
    if x%u==0:return 0
    a=pow(x%u,(u-1)//2,u)
    return -1 if a==u-1 else a
Ds=[v*w*p for v in vs for w in vs if v!=w for p in (2,3,7)]
btab={b:F((b*b)%11-3,7) for b in range(-110,101)}
f=defaultdict(F)
for D,b in product(Ds,btab):
    if gcd(D*b,c)==1:
        f[D*b%c]+=btab[b]
lhs=sum(w*char(x) for x,w in f.items())
rhs=sum(char(D) for D in Ds)*sum(w*char(b) for b,w in btab.items() if gcd(b,c)==1)
assert lhs==rhs
print("unit product convolution on active divisors and bounded quotient support")

bounds=[(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
        (".211499",".215501"),("0",".001965")]
vals=[]
for y,pi,eta,d,j in product(*[map(F,z) for z in bounds]):
    ell=d+j;s=pi+eta-ell;h=y+s+pi+eta-1;m=2*h-s;rho=eta-j;v=pi-d
    vals.append((ell+2*m-4*rho,ell+2*m-s,ell+2*m-y,
                 2*h+ell-2*s+2*m,s-h-v,h-y))
z=list(map(max,zip(*vals)))
assert z==list(map(F,["-.022032","-.129402","-.047700","-.125413","-.109773","-.090743"]))
print("combined mask frozen-target gates",list(map(float,z)))


