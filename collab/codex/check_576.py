"""Additive, multiplicative and mixed reciprocal coordinates."""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from check_574 import samples,small_boxes
from check_575 import difference


def finite():
    counts=Counter()
    exact=Counter()
    for u,r,P,D in small_boxes():
        pts=list(samples(u,r,P,D))
        pair={s:Counter() for s in product('am','ami')}
        for (l,g,a,b),(v,h,x,y) in product(pts,repeat=2):
            for m,n in pair:
                first=(a+x if m=='a' else a*x)%u
                last=(b+y if n=='a' else b*y if n=='m' else pow(b,-1,r)+pow(y,-1,r))%r
                pair[m,n][first,last]+=1
        brute=Counter()
        for four in product(pts,repeat=4):
            L,G,A,B=zip(*four)
            x,y,z,w=B
            first={'a':difference(A),'m':A[0]*A[1]-A[2]*A[3]}
            last={'a':difference(B),'m':x*y-z*w,'i':difference([pow(i,-1,r) for i in B])}
            for j,k in first.items():
                if k%u:
                    continue
                for m,n in last.items():
                    if n%r:
                        continue
                    brute[j,m]+=1
                    if m=='i' and u*difference([F(1,v) for v in G])==difference(L):
                        assert difference(L)==0 and difference([F(1,v) for v in G])==0
                        assert sorted(L[:2])==sorted(L[2:]) or L[0]+L[1]==0
                        exact[j]+=1
        assert all(brute[key]==sum(t*t for t in val.values()) for key,val in pair.items())
        counts.update(brute)
    print('hybrid counts',sorted(counts.items()),'exact inverted sums',sorted(exact.items()))
    a={F(x,y) for x in range(1,16) for y in range(1,19)}
    pairs=Counter(x*y for x,y in product(a,repeat=2))
    print('positive fractions, product collisions',len(a),sum(k*k for k in pairs.values()))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(576,'MixedCoordinatesOnTheSample')
