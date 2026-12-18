#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

# Cusp matrix on its genuine vertical and horizontal tangents, including q=1.
tangents=0
for q,C,y in product((1,2,5,9,15,35,91),(3,7,11,77),(F(1,3),F(1),F(15,7))):
    if gcd(q,C)>1:
        continue
    for a in range(q):
        if gcd(a,q)>1:
            continue
        v=pow(a*C,-1,q) if q>1 else 0
        b=(C*a*v-1)//q
        x=-F(v,q)
        u_real=C*q*x+C*v
        u_imag=C*q*y
        assert u_real==0
        n_real=C*a*x+b
        n_imag=C*a*y
        norm=u_real*u_real+u_imag*u_imag
        assert (n_real*u_real+n_imag*u_imag)/norm==F(a,q)
        assert (n_imag*u_real-n_real*u_imag)/norm==1/(C*q*q*y)
        assert (C*a*C*v-b*C*q)/(u_real*u_real-u_imag*u_imag)==-1/(C*q*q*y*y)
        tangents+=1

# Every actual Atkin divisor W_p on an E(vz) lift is the indicated swap,
# up to a literal determinant-one integral matrix acting on level one.
swaps=0
for L,div in product((30,42,70,105,210,462),(2,3,5,7,11)):
    p=div
    if L%p:
        continue
    a,d=1,pow(p,-1,L//p)
    b=(p*a*d-1)//(L//p)
    for v in range(1,L+1):
        if L%v:
            continue
        if v%p:
            assert L%(p*v)==0
            a0,b0,c0,d0=a,v*b,L//(p*v),p*d
        else:
            assert (v*b)%p==0
            a0,b0,c0,d0=p*a,(v*b)//p,L//v,d
        assert a0*d0-b0*c0==1
        swaps+=1

def powers(lam,n):
    ans=[F(1),lam]
    for j in range(2,n+1):
        ans.append(lam*ans[-1]-ans[-2])
    return ans

# Young's local Gram contraction, with the common sqrt(p) removed
# only when the Atkin column exchanges the two lifts.
contractions=0
for p,lam,i,j,flip in product((2,3,5,11,101),(F(-2),F(-3,2),F(0),F(6,5),F(2)),range(7),range(7),(0,1)):
    tau=powers(lam,7)
    inv=F(1,(p+1)*(1-p*lam*lam/F((p+1)**2)))
    alpha_scaled=lam/F(p+1)
    left=[tau[i],tau[i-1] if i else 0]
    right=[tau[j],tau[j-1] if j else 0]
    expanded=F(0)
    for u,v in product((0,1),repeat=2):
        eps=(u!=v)^bool(flip)
        exp=(u+v+int(eps)-flip)//2
        assert 2*exp==u+v+int(eps)-flip
        expanded+=inv*left[u]*right[v]*p**exp*(-alpha_scaled if eps else 1)
    a,b=left
    c,d=right
    direct=inv*(a*c+p*b*d-p*alpha_scaled*(a*d+b*c)) if not flip else inv*(a*d+b*c-alpha_scaled*(a*c+p*b*d))
    assert expanded==direct
    contractions+=1

# Exact pointwise inclusion-exclusion after retaining a common scattering measure.
boolean=0
for n in range(1,7):
    base=[F(j+3,2*j+7) for j in range(n)]
    packet=F(1)
    for a in base:
        packet*=a
    for missing in range(1<<n):
        summands=[]
        for removed in range(1<<n):
            if removed&~missing:
                continue
            old,source=F(1),F(1)
            for j,a in enumerate(base):
                if removed&(1<<j):
                    old*=a
                else:
                    source*=a
            summands.append((-1)**removed.bit_count()*old*source)
        assert sum(summands)==(0 if missing else packet)
        boolean+=1

# Restored single-zero right seed: exact P2^2 * V and actual cusp toggles.
axes=0
for primes,df,delta,Y in product(((11,13,17,19),(17,19,23,29)),(1,5,7),(1,2,3),(31,187,493)):
    r,rp,p,pp=primes
    Q=r*rp*p*pp
    for qi,mark in ((r*p,{r,p}),(rp*pp,{rp,pp})):
        L=Q*df
        P2sq=F(Y*Y,delta*delta*qi**3*L)
        V=F(delta*L*qi,Y)
        assert P2sq*V==F(Y,delta*qi**2)
        for bits in product((0,1),repeat=4):
            e1={a for a,bit in zip(primes,bits) if bit}
            Bc=set(primes)^set(primes)^{p,pp}^mark^e1
            assert Bc==({p,pp}^mark)^e1
            assert len(Bc^e1)==2
            axes+=1

main,relative_floor,floor,diag,Ubase,Vbase,origbase=[],[],[],[],[],[],[]
for X,Y,D,p,e in product(*[tuple(map(F,r)) for r in [
    ('0.14995','0.15005'),('0.25995','0.26005'),('0.199815','0.20006'),
    ('0.49995','0.50000'),('0.06245','0.06250')]]):
    N=X+Y
    B=p+e-D
    J=1-N-B
    H=2*D-J
    f=N-B
    K0,Y0=f+2*D,H+2*D
    Ds,P,sigma=F('.0008'),F('.018'),F('.001')
    main.append(6*sigma+2*Ds+f+H-N-D)
    relative_floor.append(Ds/2+(4*D+K0-1-2*P+3*Ds)/2)
    floor.append(main[-1]+relative_floor[-1])
    diag.append(6*sigma+2*Ds+4*D-1)
    Ubase.append(4*D+2*f)
    Vbase.append(6*D+Ds)
    origbase.append(K0+Y0)
assert max(main)==F('-.382240')
assert max(relative_floor)==F('.107660')
assert max(floor)==F('-.274580')
assert max(diag)==F('-.192160')
assert max(Ubase+Vbase+origbase)<2
print(f"{tangents} rational cusp/tangents, {swaps} Atkin swaps, {contractions} finite Gram contractions, "
      f"{boolean} spectral subset incidences, {axes} seed/cusp records")
print(f"32 exact corners: main {float(max(main)):.6f}; relative floor {float(max(relative_floor)):.6f}; "
      f"floor {float(max(floor)):.6f}; diagonal {float(max(diag)):.6f}")
