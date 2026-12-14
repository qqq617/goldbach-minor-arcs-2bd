"""Local projective Fourier identity and its planar scale change."""
from cmath import exp
from math import prod,pi,gcd,ceil
from itertools import product


def local(p):
    return {x:((x*x+3*x+1)%7)*p-sum((i*i+3*i+1)%7 for i in range(p))
            for x in range(p)}


def kernel(P):
    rows={p:local(p) for p in P}
    m=prod(P)
    def F(c,x):
        if gcd(c,m)>1:
            return 0
        return prod(rows[p][x*pow(c,-1,p)%p] for p in P)
    return m,F


def planes():
    count=0
    for p in (3,5,7,11,13,17,19):
        m,F=kernel([p])
        for a,b in product(range(p),repeat=2):
            z=[0]*p
            for c in range(1,p):
                for x in range(p):
                    z[(a*c+b*x)%p]+=F(c,x)
            assert len(set(z[1:]))==1 and z[0]-z[1]==p*F(b,-a)
            count+=1
    total=0
    for P in ((3,5),(3,7),(5,7)):
        m,F=kernel(P)
        roots=[exp(-2j*pi*k/m) for k in range(m)]
        rows=[(c,x,F(c,x)) for c,x in product(range(m),repeat=2)]
        for a,b in product(range(m),repeat=2):
            value=sum(v*roots[(a*c+b*x)%m] for c,x,v in rows)
            assert abs(value-m*F(b,-a))<1e-5
            total+=1
    print('exact local, product frequencies',count,total)


def poisson():
    count=lines=0
    worst=0.
    for P in ((3,5),(3,7),(5,7)):
        m,F=kernel(P)
        for C,Z in [(4.,1.2),(5.5,2.4),(8.,1.5),(3.5,3.)]:
            D=m/(C*Z)
            u,v=.38,-.13
            def w(c,x):
                return exp(-pi*((c/C-u)**2+(x/(C*Z)-v)**2))
            def dual(c,x):
                a,b=-x/(D*Z),c/D
                return exp(-pi*(a*a+b*b)-2j*pi*(u*a+v*b))
            def grid(U,f):
                n=ceil(7*U)
                k=ceil(7*U*Z)
                return sum(F(c,x)*f(c,x) for c in range(-n,n+1)
                           for x in range(-k,k+1))
            left=grid(C,w)
            right=(C/D)*grid(D,dual)
            err=abs(left-right)
            assert err<1e-7
            worst=max(err,worst)
            count+=1
            for j in range(-5,6):
                a=j/Z
                r=1+a*a
                I=exp(-pi*(u*u+v*v-(u+v*a)**2/r))/r**.5
                J=exp(-pi*(v-u*a)**2/r)/r**.5
                assert abs(C*I-C/D*D*J)<1e-10
                lines+=1
    print('Poisson tests, line integrals, largest residual',count,lines,'%.2g'%worst)


def finite():
    planes()
    poisson()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(514,'ProjectivePoissonAndLines')
