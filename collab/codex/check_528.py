"""Right-column criterion, square factors, and a continuous four-slot family."""
from math import gcd,isqrt
from itertools import product
from check_446 import marker_check
from check_445 import Q,gap


def split():
    overlap=phases=0
    for s in range(2,801):
        j=max(b for b in range(1,isqrt(s)+1) if s%(b*b)==0)
        v=s//(j*j)
        assert all(v%(d*d) for d in range(2,isqrt(v)+1))
        overlap+=int(gcd(j,v)>1)
        for c in range(2,39):
            if gcd(c,s)>1:
                continue
            for x in range(c):
                y=x*pow(j*j,-1,c)%c
                assert gcd(x,c)==gcd(y,c)
                assert (x*pow(s,-1,c)-y*pow(v,-1,c))%c==0
                phases+=1
    print('factorizations, common primes, inverse phases',799,overlap,phases)


def seam():
    # Integers in units of 1e-5. Allow y, z, t to vary subject to the
    # stated interval requirements, including sums different from one.
    count=[0]*4
    for y in range(25800,26801):
        for p,e in product((49900,50000),(6200,6250)):
            q=p+e
            cut1=2*y-37490
            cut2=y-e-10
            for x in [15100,16000,min(16000,cut1+50)]:
                if x<15100:
                    continue
                lo=x-50
                if lo<=cut1:
                    for d in (lo,cut1):
                        f=x+y+d-q
                        assert 15<=f<=2810 and marker_check(y,f,q)>=0
                        count[0]+=1
                assert max(lo,cut1)<cut2
                for d in (max(lo,cut1),cut2):
                    h=y+2*p+e-d-100000
                    assert y-e-d>=10 and 2*h-(p-d)<=-10 and 3*h-2*y<=-130
                    count[1]+=1
            for z,t in product((28000,min(29000,(y+31200)//2)),(28600,30300)):
                cut3=p-t+15
                if cut2<=cut3:
                    for d in [cut2,cut3]:
                        h=z+2*p+e-d-100000
                        assert z-e-d>=335 and 2*h-(p-d)<=-40 and 3*h-2*z<=-10000
                        count[2]+=1
                for d in [cut3,p//2]:
                    assert d<=25000 and t+e+d>=q+15 and 2*(t+e)+d<=99980 and t+e+q<=99500
                    count[3]+=1
    print('four ranges, sampled endpoints',count)


def examples():
    for pt in [(155,260,286,299),(156,267,287,290),(150,260,290,300)]:
        xs=[Q(i,1000) for i in pt]
        old=gap(xs,Q('.5'),Q('.0625'))
        assert old
        print(pt,'previous open segment(s)',[(str(a),str(b)) for a,b in old])
        assert (2*pt[2]-pt[1]<=312)==(pt[0]!=150)


def finite():
    split()
    seam()
    examples()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(528,'RightIntegersByPrimitiveMoments')
