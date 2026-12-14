from collections import Counter
from math import gcd
from itertools import product
from check_555 import wave


def finite():
    err=0.
    tests=0
    hits=0
    for u,w in product((17,19,23),(37,41)):
        r=u*w
        n=41
        m=19
        A={}
        W={}
        sample={}
        for p,h in product(range(10,27),range(-7,8)):
            if 2<=h<=6 and (u-p)%h==0:
                A[p,h]=1
            if not h or gcd(p,r*h)!=1:
                continue
            x=h*pow(p,-1,r)%r
            assert x not in sample
            sample[x]=(p,h)
            W[p,h]=abs(sum(wave(a*x*pow(s,-1,r),r)
                           for a in (-2,-1,1,2) for s in (7,11,13,29)))**2
        hits+=len(sample)
        lhs=sum(A.get(k,0)*z for k,z in W.items())
        rhs=mass=wmass=0j
        cache={(p,h,j):wave(j*p,n) for p,h in A for j in range(n)}
        for j in range(n):
            D=Counter()
            for h in range(2,7):
                for a in range(h):
                    z=sum(wave(-j*p,n)*wave(a*(p-u),h) for p in range(10,27))/h
                    d=h//gcd(a,h)
                    D[d,h]+=z
            for l in range(m):
                f=sum(wave(-l*h,m)*cache[p,h,j].conjugate() for p,h in A)
                g=sum(z*wave(-l*h,m) for (d,h),z in D.items())
                b=sum(z*wave(-j*p,n)*wave(-l*h,m) for (p,h),z in W.items())
                err=max(err,abs(f-g))
                rhs+=f*b.conjugate()
                mass+=abs(f)**2
                wmass+=abs(b)**2
                tests+=1
        err=max(err,abs(lhs-rhs/(n*m)),abs(mass/(n*m)-len(A)),
                abs(wmass/(n*m)-sum(z*z for z in W.values())))
    print('points, frequencies, error',hits,tests,err)
    assert err<1.e-6
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        h=z+s+q-1000000
        f=z+s-q
        assert 280000<min(z,s) and 2*f+100<z
        assert 2*h-s-6000<=-715 and 2*h-s-5400<=-115
        assert 130000-280000+100< -140000
    print('center m and alpha measure exponents',27500-6000,2*27500-290000)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(558,'TwoLocalFourierVariablesAtTheSample')
