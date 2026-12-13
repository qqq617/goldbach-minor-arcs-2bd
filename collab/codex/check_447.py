"""Recovery of the right prime weight by short convolutions, note 447."""
from itertools import product, combinations_with_replacement
from collections import Counter
from check_446 import I,II,plans,shapes,signs


def multiplicity(word,slots,bands):
    """Prime positions are distinct, as are integer slots with equal bands."""
    total=0
    for loc in product(range(len(slots)),repeat=len(word)):
        if len(set(loc))<len(slots):
            continue
        for h,k in enumerate(slots):
            group=[word[i] for i,j in enumerate(loc) if j==h]
            lo=sum(bands[i][0] for i in group)
            hi=sum(bands[i][1] for i in group)
            # A proper subproduct in this range must be in a numbered band
            # if both it and its complement missed the 446 table.
            # When testing membership only bands that meet [lo,hi] matter.
            hits=[r for r,(a,b) in enumerate(bands) if lo<=b and a<=hi]
            if k not in hits:
                break
            if len(hits)>1:
                rest=[word[i] for i,j in enumerate(loc) if j!=h]
                lo=max(lo,49995-sum(bands[i][1] for i in rest))
                hi=min(hi,50000-sum(bands[i][0] for i in rest))
                hits=[r for r,(a,b) in enumerate(bands) if lo<=b and a<=hi]
                if k not in hits:
                    break
            assert hits==[k],(word,slots,hits)
        else:
            total+=1
    return total


def matrix(ix,bands,words,cut,weights,want):
    assert set(shapes(bands))==set(words)
    _,i,_,_,lo,hi=plans[ix][0]
    assert i==1 and 2*lo<hi
    mat=[[multiplicity(word,w,bands) for word in words] for w in words]
    assert mat==want,mat
    for w,col in zip(words,zip(*mat)):
        assert sum(a*b for a,b in zip(weights,col))==-signs(w,bands,cut)
    print(ix,'ordered incidence',mat,'signed beta weights',weights)


def jointcut(values,slots,cut):
    # Each value acts as the exponent of a prime. The same value in
    # several slots models the same prime; powers inside a slot count once.
    groups=[set(v for v,i in zip(values,slots) if i==h) for h in set(slots)]
    coef=Counter({0:1})
    for group in groups:
        for v in group:
            for s,c in list(coef.items()):
                if s+v<=cut:
                    coef[s+v]-=c
    return sum(coef.values())


def finite():
    matrix(0,I,[(5,6),(0,3,6),(4,4,5)],15600,[1,-2,-1],
           [[1,1,1],[0,1,0],[0,0,2]])
    matrix(1,II,[(4,5),(1,3,5),(1,1,1,5)],15500,[1,-2,1],
           [[1,1,1],[0,1,3],[0,0,6]])
    stats=Counter()
    for n in range(1,6):
        for vals in combinations_with_replacement((1,2,4,5,6,8,13),n):
            for loc in product(range(3),repeat=n):
                small=[v for v in vals if v<=5]
                c=jointcut(vals,loc,5)
                if sum(small)<=5:
                    assert c==int(not small)
                    stats['exact']+=1
                else:
                    # Small factors in slot order, ties sorted inside each slot.
                    seq=[v for i,v in sorted(zip(loc,vals)) if v<=5]
                    m=next(k for k in range(1,n+1) if sum(seq[:k])>5)
                    assert 5<sum(seq[:m])<=10
                    stats['prefix']+=1
    print('cut checks',stats)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(447,'OrderedWeightInversion')
