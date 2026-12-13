"""Finite Fourier, period, norm and exponent checks for 432."""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd


def phi(q):
    return sum(gcd(x,q)==1 for x in range(q))


def phase(x):
    return exp(2j*pi*float(x%1))


def cost():
    cases=0
    for x,y,z,b,e,g in product((22999,23001),(22999,23001),
                               (22999,23001),(49999,50000),(6249,6250),(0,510)):
        if not x<=y<=z:
            continue
        f=100000-y-z-b-g-1600
        h=2*(b+e+1600)+f-100000
        assert 1886<=f<=2403 and 17580<=h<=18103
        assert f+3000<e-g and 2*f+h-x<=-90
        assert 3200+3*(100000-y-z+e-g)-200000<=-16000
        cases+=1
    print('ordered corners',cases)


def lifted():
    pairs=centers=special=allfreq=zero=0
    for A,l,a,u,v in [(28,4,3,5,11),(22,9,3,5,7),(36,6,5,7,11),
                       (28,6,3,5,11),(40,8,3,7,11),(60,10,7,11,13)]:
        L=l*a
        Q=L*u*v
        g=1+L%2
        x=next(n for n in range(2*L+1,10*L) if gcd(n*(n+L*g),A*Q)==1)
        y=x+L*g
        c=y*v
        k=pow(x*u,-1,c)
        inverse=pow(u*v,-1,a)
        M=Q//4
        def psi(m):
            return (1+m%13)*(m+1) if m<M else 0
        base=A*(1+L*g*u*k)//y
        roots=[phase(F(j,Q)) for j in range(Q)]
        fourier=[sum(psi(m)*roots[-j*m%Q] for m in range(M))/Q for j in range(Q)]
        for z in (0,1,2,3):
            b0=base-l*u*v*z*inverse
            assert (b0*y-A)%u==0 and (b0*x-A)%v==0
            assert ((b0+l*z)*x-A)%L==0
            target=psi(b0%Q)-psi(base%Q)
            total=0j
            for j in range(1,Q):
                correction=phase(F(-j*z*inverse,a))-1
                if j%a==0:
                    assert correction==0
                    zero+=1
                total+=fourier[j]*phase(F(A*j,y*Q)+F(A*g*j*k,c))*correction
                allfreq+=1
            assert abs(target-total)<1e-6
            pairs+=1
            h=gcd(A,l)
            units=[t for t in range(L) if gcd(t,L)==1]
            for m in range(L):
                nr=sum(((m+l*z)*t-A)%L==0 for t in units)
                assert nr==(phi(L)//phi(L//h) if gcd(m+l*z,L)==h else 0)
                assert nr<=h
                centers+=1
                special+=int(h>1 and nr>1)
    print('Fourier differences',pairs,'frequencies',allfreq,'deleted',zero)
    print('centers',centers,'multiple units',special)


def repetition():
    trials=0
    for L,p in [(8,2),(18,3),(21,7),(45,5),(25,5),(42,7)]:
        for m,X in product(range(1,L+1),range(1,L+1)):
            if gcd(m,p)>1 or gcd(X,L)>1:
                continue
            for d in range(-p+1,p):
                Y=X+L*d
                assert ((m*X-m*Y)%(L*p)==0)==(d==0)
                trials+=1
    print('repeated-prime differences',trials)


def finite():
    cost()
    lifted()
    repetition()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(432,'ShiftedDispersion')
