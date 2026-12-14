from cmath import exp
from functools import lru_cache
from itertools import product
from math import gcd,pi
from check_555 import wave


@lru_cache(None)
def H(p,a,b,v):
    return sum(wave(a*x-b*x*pow(1+v*x,-1,p),p)
               for x in range(p) if gcd(1+v*x,p)==1)/p


@lru_cache(None)
def K(p,a,j):
    return sum(wave(a*pow(x,-1,p)+j*x,p) for x in range(1,p))/p


def finite():
    err=0.
    rows=grams=blocks=crt=0
    for p in (5,7,11,13,17):
        m=(p-1)//2
        weights=[(t+1)*2/(m*(m+1)) for t in range(m)]
        energy=sum(t*t for t in weights)
        def trig(z):
            return abs(sum(w*exp(2j*pi*z*j) for j,w in enumerate(weights)))**2
        for a,b in product(range(p),repeat=2):
            e=sum(K(p,a,j)*K(p,b,j).conjugate() for j in range(p))
            err=max(err,abs(e+1/p-int(a==b)))
            grams+=1
            for v in range(p):
                h=H(p,a,b,v)
                d=1/p+sum(K(p,a,j)*K(p,b,j).conjugate()*wave(j*v,p)
                           for j in range(p))
                err=max(err,abs(h-d))
                if v:
                    iv=pow(v,-1,p)
                    e=wave(-(a+b)*iv,p)*K(p,b*iv%p,a*iv%p)
                    err=max(err,abs(h-e))
                rows+=1
            if a*b==0:
                continue
            for t in (.0,.13,.24,.47):
                s=sum(w*z*H(p,a,b,(j-i)%p)*exp(2j*pi*t*(j-i))
                      for i,w in enumerate(weights) for j,z in enumerate(weights))
                val=trig(t)/p+sum(K(p,a,j)*K(p,b,j).conjugate()*trig(t+j/p)
                                   for j in range(p))
                err=max(err,abs(val-s))
                assert abs(val)<=5*energy+1.e-10
                assert abs(val-energy*int(a==b))<=6*energy+1.e-10
                blocks+=1
    for p,q in ((5,7),(7,11),(11,13)):
        for v,a,b in product((-5,-2,0,1,7),range(0,p*q,5),range(0,p*q,7)):
            x,y=pow(q,-1,p),pow(p,-1,q)
            s=H(p,a*x%p,b*x%p,v%p)*H(q,a*y%q,b*y%q,v%q)
            err=max(err,abs(s-H(p*q,a,b,v)))
            crt+=1
    assert err<1.e-10
    print('local rows, Gram, weighted entries, CRT, max error',rows,grams,blocks,crt,err)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(562,'TensorBlocksOfTheTranslationAverage')
