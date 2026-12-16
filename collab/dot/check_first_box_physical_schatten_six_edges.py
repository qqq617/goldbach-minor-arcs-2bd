from collections import defaultdict, Counter
from fractions import Fraction
from itertools import combinations, permutations, product

def code_layout(kind):
    if kind == 'disjoint':
        for pair in combinations(range(4),2):
            yield [('p',) if i in pair else ('q',) for i in range(4)], list(range(4))
    else:
        for roles in permutations('ABCD'):
            caps = {'A':('p',),'B':('p','q'),'C':('q',),'D':()}
            yield [caps[r] for r in roles], [roles.index(x) for x in 'ACD']

def forest_checks():
    got=Counter()
    for kind in ['disjoint','adjacent']:
        for caps, anchors in code_layout(kind):
            occ=[(i,p) for i, cs in enumerate(caps) for p in cs]
            for mask, b in product(product([0,1],repeat=4),repeat=2):
                blocks=[[p for (k,p),a in zip(occ,mask) if a and k==i] for i in range(4)]
                parents=list(range(8))
                def c(i):
                    while parents[i]!=i:
                        i=parents[i]
                    return i
                for j in range(4):
                    if not b[j]:
                        parents[c(2*j+1)]=c((2*j+2)%8)
                for fixed in anchors:
                    assert len(blocks[fixed])<=1
                    edges=defaultdict(list)
                    for j, flags in enumerate(blocks):
                        if j!=fixed and flags:
                            x,y=c(2*j),c(2*j+1)
                            edges[x].append((y,flags))
                            edges[y].append((x,flags))
                    x,y=c(2*fixed),c(2*fixed+1)
                    assert x!=y
                    seen={x}; cursor=[(x,None,[])]
                    path=None
                    while cursor:
                        i,orig,labels=cursor.pop()
                        if i==y:
                            path=labels
                        for j,flags in edges[i]:
                            if j==orig: continue
                            assert j not in seen  # anchor edge deleted, so base graph forest
                            seen.add(j)
                            cursor.append((j,i,labels+[flags]))
                    if path is None:
                        got[(kind,'forest')]+=1
                        continue
                    assert not any(b) and len(path)==3
                    colors={p for flags in path for p in flags}
                    assert colors=={'p','q'}
                    doubles=[i for i, flags in enumerate(path) if len(flags)==2]
                    if doubles:
                        assert kind=='adjacent' and not caps[fixed] and len(doubles)==1
                        typ='middle' if doubles[0]==1 else 'end'
                    else:
                        assert any(path[j]!=path[j+1] for j in [0,1])
                        typ='single'
                    got[(kind,typ)]+=1
    return got

def affine_windows():
    u,r=11,13
    primes=(17,19,23)
    out=0
    H=4
    def norm(t): return min(t%1,(-t)%1)
    for p,q in permutations(primes,2):
        A=3
        for v,w in [(u,r),(r,u)]:
            t={p:[Fraction(A*x*pow(w*p,-1,v)%v,v) for x in range(v)],
               q:[Fraction(A*x*pow(w*q,-1,v)%v,v) for x in range(v)]}
            for a,b in product(range(v),repeat=2):
                z=[x for x in range(1,v)
                   if norm(t[p][x]-t[p][a])<=Fraction(1,H)
                   and norm(t[q][x]-t[q][b])<=Fraction(1,H)]
                shift_p=-A*a*pow(w*p,-1,v)%v
                shift_q=-A*b*pow(w*q,-1,v)%v
                R=v//H
                pts={(i,j) for i,j in product(range(-R,R+1),repeat=2)
                     if (p*(i-shift_p)-q*(j-shift_q))%v==0}
                for x in z:
                    i=(A*x*pow(w*p,-1,v)+shift_p)%v
                    j=(A*x*pow(w*q,-1,v)+shift_q)%v
                    i=i-v if i>v/2 else i
                    j=j-v if j>v/2 else j
                    assert (i,j) in pts
                assert len(z)<=len(pts)<=len(z)+1  # only ambient x=0 can be extra
                out+=1
    return out

if __name__=='__main__':
    counts=forest_checks()
    assert set(counts)=={('adjacent','forest'),('adjacent','single'),
                         ('adjacent','middle'),('adjacent','end'),
                         ('disjoint','forest'),('disjoint','single')}
    print(sum(counts.values()),'projection-pedestal-anchor charts',dict(counts))
    print(affine_windows(),'exact singleton/double lattice window charts')

