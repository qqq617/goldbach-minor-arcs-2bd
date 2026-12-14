"""Primitive lattice reflection, with the s=t terms kept on both scales."""
from math import ceil, fsum, gcd, hypot
from itertools import product
from check_520 import ray


def trace(s,c,x):
    if c%s==0:
        return 0
    t=x*pow(c,-1,s)%s
    return 2*t-(s-1)


def row(A,d,n,S,T,V,dual):
    a=-A*pow(n,-1,d)%d
    b=(A+a*n)//d
    radii={(s,t):A*s*t/(T*V) if dual else T for s,t in product(S,repeat=2)}
    R=max(radii.values())
    out=[[],[],[]]
    count=0
    for c in range(1,ceil(5*R)+1):
        for x in range(-ceil(5*R*V),ceil(5*R*V)+1):
            if (d*x-c*n)%A or gcd((b*c-a*x)//A,(d*x-n*c)//A)!=1:
                continue
            k=gcd(x,c)
            assert A%k==0 and (d*(x//k)-(c//k)*n)%(A//k)==0
            r=hypot(c,x/V)
            z={s:trace(s,c,x) for s in S}
            for (s,t),D in radii.items():
                if r>=5*D:
                    continue
                u=r/D
                w=z[s]*z[t]*T/D
                out[0].append(w*ray(u))
                if s==t:
                    out[1].append(w*ray(u))
                else:
                    out[2].append(w*(-ray(s*u)-ray(t*u)+ray(s*t*u)))
                count+=1
    return [fsum(v) for v in out]+[count]


def finite():
    worst=raw=0
    rows=0
    for (A,d,n),V in product(((10,3,2),(8,3,7),(21,5,-3)),(1.,1.5)):
        S=[s for s in (3,5,7,11) if A%s][:3]
        C=(A*min(S)*max(S)/V)**.5
        U,D1,E1,r=row(A,d,n,S,C,V,False)
        K,D2,E2,t=row(A,d,n,S,C,V,True)
        assert U>=-1e-8
        e=U+K-D1-D2
        worst=max(worst,abs(e+E1+E2))
        raw=max(raw,abs(e))
        rows+=r+t
    assert worst<1e-8 and raw>.01
    print('weighted ordered pairs, reflection errors with/without correction',rows,worst,raw)
    for s,f,z,h in product((299890,300185),(27340,27835),(289950,290050),(152240,152735)):
        assert f-s+50000<=-222055 and 10**6+f-3*s-100000>=26785
        assert z+s<=2*s and z+s-50000>=s+h
        assert f-50000<=-22165 and 2*h+f-z-s<=-246535
    print('scale boxes',16)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(538,'AOneSidedDeficitOnTheLongScale')
