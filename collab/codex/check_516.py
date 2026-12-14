"""The dilation sends a rational direction to a longer pair with the same phase."""
from math import isqrt
from fractions import Fraction as Q
from collections import Counter


def finite():
    values=Counter()
    n=skipped=terms=0
    for c in range(13,47):
        for x in range(1,c):
            for i in range(2,6):
                for j in range(2,6):
                    k=i*j
                    assert 0<k*x<k*c
                    values[k*c,k*x]+=1
                    n+=1
                    for s in [7,11,13,17,19]:
                        if c%s==0:
                            assert (k*c)%s==0
                            skipped+=1
                            continue
                        u=pow(s,-1,c)
                        v=pow(s,-1,k*c)
                        assert (v-u)%c==0
                        for h in range(1,5):
                            assert (h*k*x*v)%(k*c)==k*((h*x*u)%c)
                            terms+=1
    for (d,y),mult in values.items():
        ds=sum(1+(v*v<d) for v in range(1,isqrt(d)+1) if d%v==0)
        assert mult<=ds**2 and y%d
    print('lifts, skipped primes, phases, images, maximum multiplicity',
          n,skipped,terms,len(values),max(values.values()))
    m=0
    for j in range(0,21):
        for t in range(j,21):
            for c in range(20+j,61):
                k=max(Q(0),Q(100-t-2*c,2))
                assert 0<=k<=30 and c+k<=60
                assert 100-t-2*(c+k)<=0
                assert k+max(0,100-t-2*(c+k))==max(0,Q(100-t-2*c,2))
                m+=1
    print('scale triples',m)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(516,'SimultaneousMultiplesAndMoments')
