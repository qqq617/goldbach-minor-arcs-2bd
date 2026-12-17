from collections import Counter
from itertools import product
from math import gcd

def inv(a, q):
    return pow(a, -1, q) if q > 1 else 0

def units(q):
    return [a for a in range(q) if gcd(a, q) == 1]

def divisor(n, d):
    return n % d == 0

def characters(q):
    # all residue character exponents with common denominator phi(q)
    U = units(q)
    phi = len(U)
    H = {1 % q}
    states = [{1 % q: 0}]
    for b in U:
        if b in H:
            continue
        j, v = 1, b
        while v not in H:
            v = v * b % q
            j += 1
        new = []
        for fn in states:
            for z in range(phi):
                if (j*z - fn[v]) % phi:
                    continue
                F, bpow = {}, 1 % q
                for i in range(j):
                    for a in H:
                        F[a*bpow % q] = (fn[a] + i*z) % phi
                    bpow = bpow*b % q
                new.append(F)
        H, states = set(new[0]), new
    assert len(states) == phi
    for f in states:
        assert all((f[(a*b)%q]-f[a]-f[b]) % phi == 0 for a,b in product(U, repeat=2))
    return states

r,s,t1,t2 = 3,5,7,11
D=r*t1
passing=fail=rows=quot=0
periods=(2,4,8,13,16,26,32)
for c,J2,k0,ell,Ae in product(periods,(-2,-1,1,2),(-9,-1,1,9),(-3,2,8),(1,4,13)):
    J1=c*J2
    Q=s*t2*abs(J1)
    if gcd(k0,Q)>1:
        continue
    sg=1 if J1>0 else -1
    k=c*k0
    C=c*Q
    assert gcd(C,D)==1 and gcd(k,Q)==c
    dhlbt=-17 # any signed integer replacing d*h*b*L_beta*t1*t2
    sharp=c*dhlbt+ell*r*s
    bres=-sg*s*ell*Ae*inv(t1,c)
    for alpha0 in sorted(set(units(c)[::5]+units(c)[-1:])):
        for ash in (-1,0,1):
            alpha=alpha0+ash*c
            gamma=inv(alpha*t1*t2,c)+ash*c
            La=(1-gamma*alpha*t1*t2)//c
            theta=dhlbt+ell*La*r*s
            a=J1+k0*alpha
            A0=-sg*k0*Ae*theta*inv(D,Q)%Q
            B0=sg*s*t2*ell*gamma*k0*Ae
            K=inv(k0,C)
            for nu in (0,1,-8,bres*inv(alpha*alpha,c)-c,bres*inv(alpha*alpha,c),1+bres*inv(alpha*alpha,c)):
                ps=(nu+B0*inv(a,c))%c==0
                assert ps==((nu*alpha*alpha-bres) % c == 0)
                if not ps:
                    # fixed original n0 with x unit, geometric full lift
                    n0=next(n for n in range(Q//c) if gcd(a+k*n,Q)==1)
                    step=(nu+B0*inv(a+k*n0,Q))*Q//c
                    assert len({i*step%Q for i in range(c)})>1
                    fail+=1
                    continue
                outside= -sg*s*t2*ell*gamma*Ae +nu*alpha
                tconst= -sg*nu*inv(k,s*t2)*(C//(s*t2))
                # Group original n by Q/c and match its c lifts to c
                # possible lifts of x in C, always with y=k0^-1 x.
                for n in (0,1,Q//c-1):
                    x0=(a+k*n)%Q
                    if gcd(x0,Q)>1:
                        continue
                    for j in (0,c-1):
                        x=x0+j*Q
                        y=x*K%C
                        assert y%c==alpha%c
                        lhs=(outside+c*(nu*n+(A0+B0*n)*inv(x0,Q)))%C
                        rhs=(tconst+nu*y-sg*Ae*sharp*inv(D*y,C))%C
                        assert lhs==rhs
                        passing+=1

for c in periods:
    ch={w:characters(c//w) for w in range(1,c+1) if c%w==0}
    for n,b in product(range(-c,c+1),repeat=2):
        w=gcd(n,c)
        if gcd(b,c)!=w:
            assert all((n*y*y-b)%c for y in units(c))
            continue
        q=c//w
        bc=b//w*inv(n//w,q)%q
        chars=ch[w]
        phi=len(chars)
        for y in units(c):
            # Exponent set of the character pairing is an entire nontrivial
            # cyclic subgroup unless the original quadratic congruence holds.
            E=Counter((2*f[y%q]-f[bc])%phi for f in chars)
            assert len(set(E.values()))==1
            assert set(E)==set(range(0,phi,phi//len(E)))
            assert (len(E)==1)==((n*y*y-b)%c==0)
            quot+=1

for c,Q0,D,j in product(periods,(15,35,77),(7,11,21),(1,2,5,8)):
    qbar=c*c*Q0
    C=qbar*j
    if gcd(D,C)>1:
        continue
    r0=inv(D,qbar)
    b0=(1-D*r0)//qbar
    assert D*r0+qbar*b0==1
    for y in units(C)[::max(1,C//77)]:
        d=b0*C+D*y
        lo=D*r0*C-D*qbar*y
        assert lo%(D*qbar)==0 and gcd(lo,d)==1
        assert d%c==D*y%c and (lo+qbar*d)==C
        a=inv(d,abs(lo)) if lo else (1 if d==1 else -1)
        bp=(a*d-1)//lo if lo else 0
        assert a*d-bp*lo==1 and (D*(a+qbar*bp)*y-1)%C==0
        rows+=1

pc=[]
for zlo,V,T,H in ((0,213700,443100,-1),(0,284400,443100,6000),
                 (0,0,332800,-1),(0,0,404500,6000),
                 (20000,228500,443100,-1),(20000,299200,443100,6000),
                 (20000,0,347800,-1),(20000,0,419300,6000)):
    mx=-10**9
    for a,b,c,p,e,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-p-e+s
        h=s if H<0 else H
        assert 0<h<2*s<T
        for g in (f-1000,f):
            assert g>=zlo
            for v,z,t,ch in product((0,V or g+2*s),(zlo,g),(0,h,T),(0,2000)):
                u=T-t
                beta=v-g-2*s
                Ct=min(t,h+max(0,t-2*s))
                K=(381952+64*(5*s-1000000+ch+beta+Ct)
                    +32*max(0,2*(v+t-4*s)-3*z)
                    +32*max(0,1000000-ch+u-8*s-z)
                    +14*max(0,1000000-ch-beta-t-5*s-z))
                mx=max(mx,K)
    pc.append(mx)
assert pc==[-58432,-74112,-183744,-72064,-84032,-99712,-183744,-97664]
assert passing>1000 and fail>1000 and quot>10000 and rows>1000
print(passing,fail,quot,rows,pc)
