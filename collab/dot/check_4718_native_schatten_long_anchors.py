"""Finite checks of long-mark realignments, label partition inequality, and exact margins."""
from fractions import Fraction as F
from itertools import product
from math import gcd, pi, prod,isqrt
import numpy as np

rng=np.random.default_rng(471837)
nx,ny,nv=2,3,3
X=rng.integers(-3,4,(nv,nx,ny))+1j*rng.integers(-3,4,(nv,nx,ny))
def quart(A):
    B=A@A.conj().T
    return sum((B.real*B.real+B.imag*B.imag).flat)
def trace4(A,B,C,D):
    return np.trace(A@B.conj().T@C@D.conj().T)
K_L=np.einsum('vxy,vzy->xzy',X,np.conj(X))
K_R=np.einsum('vxy,vxw->xyw',X,np.conj(X))
A=np.einsum('vxy,wxy->xvyw',X,np.conj(X)).reshape(nx*nv,ny*nv)
direct=sum(np.conj(K_L[x,z,y])*K_L[x,z,w]*K_R[x,y,w]*np.conj(K_R[z,y,w])
           for x,z,y,w in product(range(nx),range(nx),range(ny),range(ny)))
assert quart(A)==direct.real and direct.imag==0
assert quart(A)<=np.sqrt((ny*abs(K_L)**4).sum()*(nx*abs(K_R)**4).sum())+1e-7
print('explicit two-label crossing/internal realignment')

# Every legal at-least equality partition of the eight long slots. Use two choices per label
# and exact small Gaussian integers for matrices, then compare with the PSD relaxation.
Ts=X[:2]
zero=np.zeros((nx,ny),complex)
def pat(s=()):
    if len(s)==8: yield s;return
    for j in range(max(s,default=-1)+2):
        if len(s)%2 and j==s[-1]:continue
        yield from pat(s+(j,))
def read(A,b):
    f=b[0];g=b[1]
    if f is not None and g is not None and f==g:return zero
    return sum((Ts[v]*Ts[w].conj() for v in range(2) for w in range(2)
                if v!=w and (f is None or f==v) and (g is None or g==w)),zero.copy())
Nread=0
for pattern in pat():
    lab=sorted({a for a in pattern if pattern.count(a)>1})
    slots=[tuple(pattern[2*i:2*i+2]) for i in range(4)]
    sets=[set(b)&set(lab) for b in slots]
    cross=(sets[0]|sets[1])&(sets[2]|sets[3])
    ah=[]
    def block(i,assignment):
        return read(A,[assignment.get(a) for a in slots[i]])
    for i in range(4):
        Z,T=sorted(sets[i]&cross),sorted(sets[i]-cross)
        blocks=[]
        for zz in product(range(2),repeat=len(Z)):
            blocks.append([block(i,dict(zip(Z+T,zz+tt))) for tt in product(range(2),repeat=len(T))])
        ah.append(np.block(blocks))
    exact=0j
    for vv in product(range(2),repeat=len(lab)):
        arr=dict(zip(lab,vv))
        exact+=trace4(*(block(i,arr) for i in range(4)))
    bound=prod(quart(a)**.25 for a in ah)
    assert abs(exact)<=bound+1e-7,(pattern,exact,bound)
    Nread+=1
assert Nread>1000
print('exact label graph partitions and Schatten bounds:',Nread)

# Full-additive autocorrelation mean, left diagonal and right p0 blocks.
u,v0,p0=31,37,3
r=v0*p0;c=u*r
def e(k):return np.exp(2j*pi*((k%c)/c))
eps=[]
for p in (2,5):
    for a in range(-5,6):
        if gcd(a,p)==1:
            eps.append((p,a,a*pow(p,-1,c)%c))
unit=np.array([j for j in range(c) if gcd(j,c)==1])
Xall=np.arange(c)
Fv=sum((e(k*Xall) for p,a,k in eps))
for q,other in ((u,r),(r,u)):
    zs=[z for z in range(1,q) if gcd(z,q)==1]
    lifts=[(1+other*((z-1)*pow(other,-1,q)%q))%c for z in zs]
    G=np.array([[sum(Fv[(z*Xall)%c]*Fv[(w*Xall)%c].conj())/len(unit)
                for w in lifts] for z in lifts])
    U=np.array([[sum(Fv[(z*unit)%c]*Fv[(w*unit)%c].conj())/len(unit)
                for w in lifts] for z in lifts])
    counts=sum(1 for p,a,k in eps if a%p0==0)
    pred=np.array([[len(eps) if z==w else counts if q==r and z%v0==w%v0 else 0
                    for w in zs] for z in zs])*c/len(unit)
    assert np.max(abs(G-pred))<1e-10
    assert np.min(np.linalg.eigvalsh(G-U))>-1e-10
    assert np.max(np.sum(abs(U)**4,axis=1))<=np.max(np.linalg.eigvalsh(G))**4+1e-7
print('full-additive mean matrices and restricted-unit PSD')

# Actual same-y/same-x support candidates and the affine two-progression intersections.
c=u*r
H,R=13,3
B=c*R//H
vs=[41,43,47,53]
def normshort(q,v,w):
    L=isqrt(q)+4
    return min(max(abs(a),abs(b)) for a,b in product(range(-L,L+1),repeat=2)
               if (a or b) and (v*a-w*b)%q==0)
cases=0
for q,ambient in ((u,r),(r,u)):
    starts=[a for a in range(1,q) if gcd(a,q)==1]
    for x,z in product(starts[:7],repeat=2):
        if x==z:continue
        E={}
        for v in vs:
            Sx={v*b%ambient for b in range(-B,B+1) if v*b%q==x}
            Sz={v*b%ambient for b in range(-B,B+1) if v*b%q==z}
            inter=Sx&Sz
            if inter:
                # The gap h in b'-b=ambient*h is selected independently of shared coord.
                assert any(h and v*h%q==(z-x)*pow(ambient,-1,q)%q
                           for h in range(-2*B//ambient-1,2*B//ambient+2))
                E[v]=inter
        for v,w in product(E,repeat=2):
            lam=normshort(ambient,v,w)
            L=2*B/q+2
            assert len(E[v]&E[w])<=16*(1+L**2/ambient+L/lam)
            cases+=1
assert cases>0
print('overlapping offdiagonal CRT peak APs and actual gap support:',cases)

bounds=[(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
        (".211499",".215501"),("0",".001965")]
vals=[]
for y,pi,eta,d,j in product(*[map(F,z) for z in bounds]):
    ell=d+j;s=pi+eta-ell;h=y+s+pi+eta-1;f=y-ell;v=pi-d;m=2*h-s
    rho=eta-j
    vals.append((2*m-f,ell-v/2+2*m+max(rho-h,(rho-h-y)/4),
                 ell-v+2*m,2*h+ell-2*s+2*m,h+rho-y,
                 max(2*(rho-h),(rho-h-y)/2),2*(y+rho-h)-y,2*(s+rho-h)-s))
worst=list(map(max,zip(*vals)))
assert worst[:6]==list(map(F,["-.047700","-.019477","-.067551","-.125413","-.028892","-.188374"]))
assert list(map(min,zip(*vals)))[6:]==list(map(F,[".038011",".117748"]))
print('normalized independent gate margins',list(map(float,worst)))


