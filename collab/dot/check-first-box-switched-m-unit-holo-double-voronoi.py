#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm

# The genuine q-cusp for composite denominators, with exact vertical coordinates.
cusp=0
for q,comp,y in product((1,5,11,15,35,77,121), (7,13,91), (F(1,2),F(3,5),F(7,3))):
    if gcd(q,comp)!=1:
        continue
    for a in (range(q) if q>1 else (0,)):
        if gcd(a,q)!=1:
            continue
        d=pow(a*comp,-1,q) if q>1 else 0
        b=(a*d*comp-1)//q
        assert a*d*comp-b*q==1
        if q>1:
            assert d==(pow(a,-1,q)*pow(comp,-1,q))%q
        zr,zi=-F(d,q),1/(q*q*comp*y)
        ar,ai= a*comp*zr+b,a*comp*zi
        cr,ci= q*comp*zr+d*comp,q*comp*zi
        norm=cr*cr+ci*ci
        assert (ar*cr+ai*ci)/norm==F(a,q)
        assert (ai*cr-ar*ci)/norm==y
        # det of the numerator matrix is comp, as required for normalized W_comp.
        assert a*comp*d*comp-b*q*comp==comp
        cusp+=1

# Signed digit peak cancellation, including partially reduced q1 denominators and zero.
peaks=0
for q1,q2,df,delta,M in product((35,55),(39,91),(1,19),(1,2,3),range(-22,23)):
    if gcd(q1,q2*df*delta)!=1:
        continue
    b0=gcd(q1,M)
    qq=q1//b0
    a=(M*delta*pow(q2,-1,q1))%q1
    assert a%b0==0
    if qq>1:
        assert gcd(a//b0,qq)==1
        assert pow((a//b0)*(b0*q2*df),-1,qq)==pow((M//b0)*delta*b0*df,-1,qq)
    else:
        assert a==0
    H,Y=19,1437
    V=F(delta*df*q2*q1*q1,b0*Y)
    P2sq=F(H*H*Y*Y*b0,delta*delta*q1**4*q2*df)
    assert P2sq*V==F(H*H*Y,q1*q1*delta)
    peaks+=1

# Clean full-right prefactors checked without numerical square roots.
for D,H,N,Fx in product((101,103),(29,41),(5003,7193),(3,13)):
    Q=D**4
    A=F(N*N*D*D,Fx*H)
    k0=Fx*D*D
    assert F(Fx*Fx*Q,k0)==k0
    Bc=D*D
    T=F(D**4,H)
    Csq=F(A*k0*T,Bc)
    C=F(N*D**3,H)
    assert C*C==Csq and F(D*C,T)==N
    assert F(H*H,D**3)*F(D*D,H)==F(H,D)
    assert F(C,D*D)*F(1,D*C)==F(1,D**3)
    assert k0*F(H,D)*F(1,D**3)==F(Fx*H,D*D)

# Local old prefactor/thinning versus arithmetic opposing-cusp level.
old=0
for p,opposite,u,v in product((2,3,5,7,17,103),(0,1),(0,1),(0,1)):
    # (sqrt B'/L')/(sqrt B/L)=p for non-opposing, sqrt(p) for opposing.
    geom2=p**(2-opposite)
    lift1, lift2=p**u,p**v
    eps=(u!=v)^bool(opposite)
    Gram2=F(lift1*lift2,(p+1)**2)
    if eps:
        Gram2*=F(4*p,(p+1)**2)
    # Record a fixed constant per prime; hard masses are at most O(1).
    assert geom2*Gram2/F(lift1**2)<=4
    old+=1

boolean=0
for n in range(7):
    J=range(1<<n)
    for missing in J:
        assert sum((-1)**mask.bit_count() for mask in J if mask&~missing==0)==(missing==0)
        boolean+=1

# In the common lcm Fourier congruence every dual value determines one
# A* x^{-1} residue mod c, even when c shares q or A* and at ell=0.
root=0
for c,q,A,B,a in product(range(3,25),(1,5,9,15),(1,3,7,15),(1,2,7),(0,1,2)):
    if gcd(c,B)!=1:
        continue
    L=lcm(c,q)
    roots={}
    for x in range(1,c):
        if gcd(x,c)!=1:
            continue
        ell=(L//c*A*pow(B*x,-1,c)+L//q*a)%L
        roots.setdefault(ell,[]).append(x)
    for ell,xs in roots.items():
        assert len(xs)<=gcd(A,c)
        rhs=ell-L//q*a
        assert rhs%(L//c)==0
        assert all((A*pow(B*x,-1,c)-rhs//(L//c))%c==0 for x in xs)
        root+=1

# Exact closed frame. The regenerated floor check uses Y>=A^.367.
main,diag,floor,ymin=[],[],[],[]
for X,Y,D,p,e in product(*[tuple(map(F,r)) for r in [
    ('0.14995','0.15005'),('0.25995','0.26005'),('0.199815','0.20006'),
    ('0.49995','0.50000'),('0.06245','0.06250')]]):
    N=X+Y
    B=p+e-D
    J=1-N-B
    H=2*D-J
    f=N-B
    K0=f+2*D
    main.append(f+H-N-D+2*F('.0008'))
    diag.append(4*D-1+2*F('.0008'))
    floor.append((4*D+K0-1-F('.367')-2*F('.018')+3*F('.0008'))/2)
    ymin.append(2*H+2*D-2*F('.188'))
assert max(main)==F('-.388240')
assert max(diag)==F('-.198160')
assert max(floor)==F('-.076240')
assert min(ymin)==F('.367860')
print(f"{cusp} exact cusp points, {peaks} right peaks, {old} old orientations, {boolean} newspace incidences, {root} lcm root cases")
print(f"32 corners: main {float(max(main)):.6f}; diag {float(max(diag)):.6f}; floor {float(max(floor)):.6f}; min Y {float(min(ymin)):.6f}")
