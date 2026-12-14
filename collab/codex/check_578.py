"""Gauss expansion and the factored sample transform on primitive characters."""
from cmath import exp
from math import pi,gcd
from itertools import product
from check_574 import samples
from check_577 import transform


def add(q,t):
    return exp(2j*pi*(t%q)/q)


def finite():
    n=0
    z=0
    error=0.
    for u,r in ((5,13),(7,17),(11,19)):
        c=u*r
        A=18
        pts=list(samples(u,r,2,2))
        U,R=transform(u,'m'),transform(r,'m')
        S=(7,11,13,17,19)
        # Include primes dividing c in the coefficient table.
        H=(-2,-1,1,2)
        aux={(s,a):(a+s*1j)/s**2 for s,a in product(S,H)}
        den=[(s,a) for s,a in aux if c%s]
        true=[]
        V=[]
        for x in range(c):
            row=[sum(aux[s,a]*add(c,A*a*x*pow(s,-1,c)) for a in H) for s in S if c%s]
            V.append(sum(abs(t)**2 for t in row))
            true.append(abs(sum(row))**2-V[-1] if gcd(x,c)==1 else 0)
        G=[]
        for m,i in product(range(u-1),range(r-1)):
            char=[U[m][x%u]*R[i][x%r] for x in range(c)]
            samp=sum(char[g*pow(u-l*g,-1,c)%c] for l,g,b,t in pts)
            fac=sum(U[m][(-pow(l,-1,u))%u]*R[i][g]*R[i][(u-l*g)%r].conjugate()
                    for l,g,b,t in pts)
            f=sum(a*b for a,b in zip(true,char))
            error=max(error,abs(fac-samp))
            G.append(f*samp.conjugate())
            if m and i:
                tau=sum(char[x]*add(c,x) for x in range(c))
                assert abs(abs(tau)**2-c)<1.e-9
                B=0j
                for (s,a),(t,b) in product(den,repeat=2):
                    if s==t:
                        continue
                    k=a*t-b*s
                    B+=aux[s,a]*aux[t,b].conjugate()*char[k%c].conjugate()*char[s*t%c]
                    z+=int(gcd(c,k)>1)
                error=max(error,abs(tau*char[A%c].conjugate()*B-f))
                n+=1
        E=sum(true[g*pow(u-l*g,-1,c)%c] for l,g,b,t in pts)
        error=max(error,abs(sum(G)/len(G)-E))
    assert error<1.e-9
    print('primitive characters, nonunit terms, max error',n,z,error)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(578,'RationalDifferencesInPrimitiveCharacters')
