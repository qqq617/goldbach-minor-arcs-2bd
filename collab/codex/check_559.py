from cmath import exp
from itertools import product
from math import gcd
from check_555 import wave


def table(q):
    for u in range(2,q):
        powers=[pow(u,i,q) for i in range(q-1)]
        if len(set(powers))==q-1:
            return {a:i for i,a in enumerate(powers)}
    raise AssertionError(q)


def finite():
    A=12
    primes=(11,13,17,19,23)
    ps=(29,31)
    qs=(37,41,43)
    a={s:exp(1j*s) for s in primes+qs}
    b={i:1+i/9+1j/3 for i in range(-5,6) if i}
    nr=nl=nc=0
    err=0.
    for p,q in product(ps,qs):
        r=p*q
        S={s:x for s,x in a.items() if r%s}
        M={x:sum(y*z*wave(A*i*x*pow(s,-1,r),r)
                 for s,y in S.items() for i,z in b.items()) for x in range(r)}
        nr+=1
        for u,v in ((p,q),(q,p)):
            left=right=0.
            indices=table(v)
            for x in range(1,v):
                T=sum(y*z*wave(A*i*x*pow(s,-1,v),v) for s,y in S.items()
                      for i,z in b.items())
                err=max(err,abs(M[u*x]-T))
                left+=abs(T)**2
                nl+=1
            for j in range(v-1):
                def chi(n):
                    return wave(j*indices[n%v],v-1)
                gauss=sum(chi(x)*wave(x,v) for x in range(1,v))
                err=max(err,abs(abs(gauss)**2-(1 if not j else v)))
                term=gauss*sum(y*chi(s) for s,y in S.items())*sum(
                    z*chi(i).conjugate() for i,z in b.items())
                right+=abs(term)**2/(v-1)
                nc+=1
            err=max(err,abs(left-right))
        assert sum(1 for x in range(1,r) if gcd(x,r)>1)==p+q-2
    assert err<1.e-8
    print('moduli, reductions, characters, max error',nr,nl,nc,err)
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        h=z+s+q-1000000
        assert h-z<=-137215 and 3*h-z-s<=-131635
        assert s+h<2*z and z<s
    print('endpoint tests',8)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(559,'RemovingThePartialZeroClasses')
