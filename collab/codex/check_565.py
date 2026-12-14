from itertools import permutations
from math import gcd,hypot
from check_520 import ray
from check_564 import z,average


def adjusted(t,ps):
    out=0.
    for m in range(1<<len(ps)):
        w=t
        sign=1
        for i,p in enumerate(ps):
            if m>>i&1:
                w*=p
                sign=-sign
        out+=sign*ray(w)
    return out


def star_sum(T,V,ps,func):
    z0=0j
    n=0
    for c in range(1,1+int(5*T)):
        for x in range(-int(5*T*V),1+int(5*T*V)):
            if gcd(c,x)>1:
                continue
            y=hypot(c,x/V)/T
            if y>=5:
                continue
            z0+=adjusted(y,ps)*func(c,x)
            n+=1
    return z0,n


def finite():
    err=0.
    n=cases=0
    H=1
    V=3
    for s,t,u in permutations((3,5,7)):
        m=s*t*u
        def prod(c,x):
            b=abs(z(s,H,c,x))**2-average(s,H)*(c%s!=0)
            return b*z(t,H,c,x)*z(u,H,c,x).conjugate()
        for T in (3,5,9):
            D=m/(T*V)
            left,k=star_sum(T,V,(s,t,u),prod)
            right,l=star_sum(D,V,(s,t,u),prod)
            n+=k+l
            err=max(err,abs(left+T/D*right))
            cases+=1
    assert err<1.e-9
    print('triple reflections, weighted directions, max error',cases,n,err)
    ranges=0
    for S in range(3,31):
        for H in range(1,S):
            for M in (S*H,S*(S+H)/2,S*S):
                D=S*S*H/M
                V=S/H
                assert D>=H-1.e-9 and D<=S+1.e-9 and D*V>=S-1.e-9
                b=(M/D)*(D*D*V*S*H**2+V*S*H**4)
                check=S**4*H**2+M*M*V*H**2*(H/S)
                assert abs(b/check-1)<1.e-9
                ranges+=1
    print('length triples',ranges)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(565,'ARepeatedPrimeAtTheTripleScale')
