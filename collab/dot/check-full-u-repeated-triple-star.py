from itertools import product
from fractions import Fraction as F


def graph(m, links):
    adj=[[] for _ in range(8)]
    for a,b,s in links:
        adj[a].append((b,s))
        adj[b].append((a,-s))
    coords=[None]*8
    nc=0
    for a in range(8):
        if coords[a] is not None:
            continue
        coords[a]=(nc,0)
        todo=[a]
        while todo:
            v=todo.pop()
            j,x=coords[v]
            for w,s in adj[v]:
                nw=(j,(x+s)%m)
                if coords[w] is None:
                    coords[w]=nw
                    todo.append(w)
                else:
                    assert coords[w]==nw
        nc+=1
    return nc,coords


cases=0
for m,d,eps,breakleft in product((2,3,5,7),range(4),
                                   product((0,1),repeat=3),product((0,1),repeat=2)):
    active=[j for j in range(4) if j!=d]
    mask=dict(zip(active,eps))
    offs={j:(5*j+3)%m for j in active if not mask[j]}
    bands=[(2*j,2*j+1,delta) for j,delta in offs.items()]
    broken={j for j,is_broken in zip((1,3),breakleft) if is_broken}
    edges=[(2*j+1,(2*j+2)%8,0) for j in range(4) if j not in broken]
    kE=sum(eps)+sum(breakleft)
    ncomp,pos=graph(m,bands+edges)
    assert ncomp==1+kE
    for j in active:
        assert len({pos[2*j][0],pos[2*j+1][0]})==1+mask[j]
    if kE:
        assert pos[2*d][0]!=pos[2*d+1][0]
        assert m**(ncomp-2)==m**(kE-1)
    else:
        assert pos[2*d][0]==pos[2*d+1][0]
        assert (pos[2*d+1][1]-pos[2*d][1]+sum(offs.values()))%m==0
    cases+=1

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(s-2*(z+s+q-1)+F('.0081') for z,s,q in C)==F('.003510')
print(f'{cases} exact one-axis triple-star forest and forced-offset cases; corner .003510')
