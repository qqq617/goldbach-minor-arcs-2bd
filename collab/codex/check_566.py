from itertools import product
from math import gcd,hypot
from check_520 import ray
from check_564 import z


def kernel(t,primes):
    if t>5:
        return 0.
    if not primes:
        return ray(t)
    return kernel(t,primes[1:])-kernel(t*primes[0],primes[1:])


def finite():
    left=(3,5)
    right=(7,11,13)
    V=4
    M=21
    D=43*43/(V*M)
    A={(s,t):(1.+s*t/100)/(1.+(s-t)**2/20)+1j*(s-4)*(t-9)/8
       for s,t in product(left,right)}
    assert abs(A[3,7]*A[5,11]-A[3,11]*A[5,7])>.01
    err=0.
    n=0
    for t,u in ((7,11),(7,13),(11,13)):
        ps=(3,5,t,u)
        m=3*5*t*u
        B=m/(M*V)
        cur=var=corr=0j
        for scale in (M,B):
            for c in range(1,1+int(5*max(scale,D))):
                if any(c%p==0 for p in ps):
                    continue
                for x in range(-int(5*max(scale,D)*V),1+int(5*max(scale,D)*V)):
                    if gcd(c,x)!=1:
                        continue
                    w=hypot(c,x/V)
                    if w>=5*max(scale,D):
                        continue
                    F=sum(A[s,t]*A[l,u].conjugate()*z(s,1,c,x)*z(t,1,c,x)
                          *(z(l,1,c,x)*z(u,1,c,x)).conjugate()
                          for s,l in ((3,5),(5,3)))
                    base=M/scale*ray(w/scale)
                    exact=M/scale*kernel(w/scale,ps)
                    ref=base if scale==M else M/D*ray(w/D)
                    cur+=F*ref
                    var+=F*(base-ref)
                    corr+=F*(exact-base)
                    n+=1
        err=max(err,abs(cur+var+corr))
    assert err<1.e-7
    print('directions, max error after scale and divisor corrections',n,err)
    nr=0
    for c in range(1,16):
        for x in range(-15,16):
            v={(s,t):a*z(s,1,c,x)*z(t,1,c,x) for (s,t),a in A.items()}
            tot=abs(sum(v.values()))**2
            z0=sum(abs(sum(v[s,t] for t in right))**2 for s in left)
            z1=sum(abs(sum(v[s,t] for s in left))**2 for t in right)
            diag=sum(abs(y)**2 for y in v.values())
            dif=sum(y*w.conjugate() for (s,t),y in v.items() for (p,q),w in v.items()
                    if s!=p and t!=q)
            assert abs(tot-z0-z1+diag-dif)<1.e-8
            nr+=1
    print('row and column decompositions',nr)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(566,'AProjectiveSieveForPrimePairs')
