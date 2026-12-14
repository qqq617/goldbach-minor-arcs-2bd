"""Exact finite checks of the complementary triples and the log weight of 482.
Size unit is 10^-6. The grids are diagnostics, separate from the Lean proofs.
"""
from collections import Counter
from itertools import combinations

M=10**6


def ordered(n,t,lo,step):
    if n==1:
        if t>=lo:yield (t,)
        return
    for a in range(lo,t//n+1,step):
        for rest in ordered(n-1,t-a,a,step):
            yield (a,)+rest


def finite():
    count=Counter()
    qgrid=(549500,550000,552000,552100,555000,558000,561000,562500)
    for xs in ordered(6,M,140000,2000):
        x,y,z,t,u,w=xs
        sums=(y+t+w,x+t+w,x+z+w,x+y+w)
        for q in qgrid:
            if t+u+w>q+200:
                count['324']+=1
                continue
            m3=max(1560000,1008000+q)
            if any(3*max(v,M-v)<=m3 for v in sums):
                count['near half']+=1
                continue
            assert m3<=3*(x+y+w)
            assert 145760<=z<=160000 and u<=188480 and w<=271180
            if 2*w<=q-125200:
                count['small w']+=1
                continue
            assert 212150<=w<=271180
            # Two branches in the original piecewise logarithmic weight.
            den=15*M if w<=250000 else 12*M+3*w
            for a in xs:
                if a<=250000:assert 12*(M-a)<=den
            count['lower strip']+=1
            for e in (q-500000,62500):
                for r in (e,e-100):
                    if r<30500:continue
                    f=x+y+w-q+r
                    sigma=x+2*r
                    delta=z+t+u-3*x+(500000-q+e)+8*(62500-e)+7*(e-r)
                    assert 2*q+f+3*sigma+delta==2*M
                    assert 0<=max(u-x,500000-q+e,8*(62500-e),7*(62500-r))<=delta
                    count['delta']+=1
                    if delta==0:
                        count['endpoint']+=1
                        assert x==y==z==t==u and q==562500 and e==r==62500
    print('six slots',dict(count))
    assert count['endpoint'] and count['lower strip'] and count['small w'] and count['near half']
    seven=Counter()
    for xs in ordered(7,M,134000,1000):
        s=xs[-1]
        for q in (529000,531250,545000,552500,557500,562500):
            i=next(i for i in range(3) if sum(xs[i:i+3])+s>=q+200)
            n=sum(xs[i:i+3])+s
            assert n<=599200 and n-s+q<=991600 and s<=198400
            seven[i]+=1
    print('seven slots',dict(seven))
    assert len(seven)==3
    # Unrestricted multiplicity before order and endpoint tests.  A parent is
    # a singleton followed by three slots, with the three slots unordered.
    from itertools import permutations
    for n,want in [(5,30),(6,90),(7,105)]:
        parents=Counter()
        for perm in permutations(range(n)):
            for pairs in combinations(range(3),n-4):
                slots=[]
                pos=1
                for i in range(3):
                    end=pos+1+int(i in pairs)
                    slots.append(tuple(sorted(perm[pos:end])))
                    pos=end
                key=perm[0],tuple(sorted(slots))
                parents[key]+=1
        assert len(parents)==want and set(parents.values())=={6*2**(n-4)}
        print(n,'labels, raw parents',len(parents))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(482,'SixPrimeWeightTransfer')
