"""Enumerate all choices of a merged pair and a marked singleton in 483."""
from collections import Counter
from itertools import combinations, permutations
from check_478 import Form,M,vertices_of,dot

a,b,c,d=[Form(int(i==h) for i in range(5)) for h in range(4)]
k=M-a-b-c-d
fs=[a-144900,b-a,c-b,155100-c,d-253700,271200-d,k-286100,301600-k,
    a+d-402900,417000-c-d,562800-d-k,562800-b-c-d]


def routes(vals,scale=1):
    """Ties of exponents are allowed. Factors with different labels remain distinct."""
    marks=Counter()
    for i,l in combinations(range(5),2):
        pair=vals[i]+vals[l]
        for u in range(5):
            if u in (i,l):continue
            mark=vals[u]
            if mark>250000*scale:continue
            tri=[v for ix,v in enumerate(vals) if ix not in (u,i,l)]+[pair]
            if 2*max(tri)>=sum(tri):continue
            x,y,z,w=sorted([mark]+tri)
            if x<142840*scale or y>277400*scale or max(x+w,y+z)<=512000*scale:continue
            if w<=354600*scale and 521100*scale<=y+w<=562900*scale:
                assert l<3 and u<3
                marks['short',u]+=1
            if (374600*scale<=w and y+w<=563000*scale and
                    z>=max(274750*scale,w-126000*scale) and w==pair):
                assert i<3 and l==3 and u<3
                marks['long',u]+=1
    assert marks==Counter({(kind,i):s for kind,s in [('short',1),('long',2)] for i in range(3)})
    # Linear identity in five formal logarithms. Test each basis vector.
    for i in range(5):
        source=sum(2*mult*(i!=u) for (_,u),mult in marks.items())
        ordered=sum(3-(i in triple) for triple in permutations(range(3)))
        assert source==ordered
    return sum(marks.values())


def finite():
    verts,_=vertices_of(fs,4)
    assert len(verts)==29
    total=0
    for v in verts:
        total+=routes([dot(f,v) for f in [a,b,c,d,k]],v[-1])
    print('vertices, valid parent assignments',len(verts),total)
    for g in (k-b-c,b+c-k):
        vv,_=vertices_of(fs+[g],4)
        assert all(max(dot(k+d,v),dot(b+c+d,v))>=552220*v[-1] for v in vv)
        assert any(max(dot(k+d,v),dot(b+c+d,v))==552220*v[-1] for v in vv)
        print('branches for the larger product',len(vv))
    grid=0
    for aa in range(145,156):
        for bb in range(aa,156):
            for cc in range(bb,156):
                for dd in range(254,272):
                    v=(1000*aa,1000*bb,1000*cc,1000*dd,1)
                    if not all(dot(f,v)>=0 for f in fs):continue
                    vals=[dot(f,v) for f in [a,b,c,d,k]]
                    grid+=1
                    total+=routes(vals)
    print('grid, cumulative valid parents',grid,total)
    assert total==9*(grid+len(verts))
    assert routes([150000,150000,150000,260000,290000])==9


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(483,'NineParentWeights')
