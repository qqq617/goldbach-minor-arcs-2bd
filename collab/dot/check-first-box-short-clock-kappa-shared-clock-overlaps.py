#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(x,n):
    return pow(x,-1,abs(n)) if abs(n)>1 else 0

def factors(n):
    out=[]
    p=2
    while p*p<=n:
        a=0
        while n%p==0:
            n//=p
            a+=1
        if a:out.append((p,a))
        p+=1
    if n>1:out.append((n,1))
    return out

same=opp=shift=overlap_poles=bad=0
for p,b,c in ((7,11,13),(11,13,17)):
    A=216
    q,qp=p*b,p*c
    for z,d,h,hp,sg in product((-25,-18,16,27,49,121),(-3,-2,1,2,3),
                             range(1,p),range(-p+1,p),(-1,1)):
        if gcd(z,p*b*c)>1 or hp==0 or (h*c-hp*b)%p:continue
        T=h*c-hp*b
        E=T//p
        assert T and gcd(E,b*c)==1
        for U in range(1,21):
            Up=U+z*d
            if gcd(U*Up,p*b*c*z)>1:continue
            L0=A*inv(U,z)%abs(z)
            hz=(hp*inv(qp,z)-h*inv(q,z))%abs(z)
            inverse_z=F(sg*hz*L0,z)
            # Common p belongs to U, hence b,c see U'.
            K=Up+p*0
            term=F(-sg*A*h*inv(z*b*U,p),p)+F(-sg*A*h*inv(z*p*K,b),b)
            term+=F(sg*A*hp*inv(z*c*U,p),p)+F(sg*A*hp*inv(z*p*K,c),c)
            target=F(-sg*A*E*inv(K,z*b*c),z*b*c)
            assert (inverse_z+term-target).denominator==1
            same+=1
            # Now p is on U in q and U' in q'; b on U', c on U.
            p_left=F(-sg*A*h*inv(z*b*U,p),p)+F(sg*A*hp*inv(z*c*Up,p),p)
            lam=-sg*A*h*inv(z*b,p)%p
            p_right=F(lam*inv(U,p)-lam*inv(Up,p),p)
            assert (p_left-p_right).denominator==1
            assert gcd(A*T,z)==gcd(sg*hz*A,z)
            opp+=1
        for m in range(1,2*p+1):
            s=b*m%p
            if not s:
                assert m%p==0
                bad+=1
                continue
            left={0,(-z*d)%p}
            right={(-s)%p,(-s-z*d)%p}
            assert left!=right and len(left)==len(right)==2
            overlap_poles+=len(left&right)==1
            shift+=1

gweights=0
for n,Ae,m in product(range(2,70),(3,12,216,71),range(1,10)):
    fs=factors(n)
    zs=1
    zf=1
    for ell,k in fs:
        if k==1:zs*=ell
        else:zf*=ell**k
    assert n==zs*zf and gcd(zs,zf)==1
    assert gcd(zs,Ae*m)<=gcd(zs,Ae)*gcd(zs,m)
    gweights+=1
assert min(same,opp,shift,overlap_poles,bad,gweights)>0

corn=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y; B=p+e0-D; FF=N-B
    H=2*D-(1-N-B); J=2*D-H; a=F('.018')
    base=2*a+H-D
    corn.append((2*a+2*H-2*D,2*a+H-FF-B/2,base-J,base-B,base-D,
                 base+(D-N)/2,base+D/2+B/4-N/2,base-D/2))
out=list(map(max,zip(*corn)))
assert out==list(map(F,('-.018800','-.020220','-.218615','-.353840','-.191215',
                        '-.096420','-.005810','-.0913075')))
print(f"{same} signed same-clock joins, {opp} opposite-clock two-pole phases")
print(f"{shift} shifted-pole rows incl {overlap_poles} one-pole overlaps, {bad} zero shifts, {gweights} squarefull/gcd checks")
print(f"{len(corn)} exact frame corners; {float(out[1]):+.6f} same clock, {float(out[6]):+.6f} opposite")
