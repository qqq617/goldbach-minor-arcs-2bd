from fractions import Fraction as F
from itertools import permutations, product


def components(m,links):
    adj=[[] for _ in range(8)]
    for v,w,t in links:
        adj[v].append((w,t))
        adj[w].append((v,-t))
    coords=[None]*8
    n=0
    for v in range(8):
        if coords[v] is not None:
            continue
        coords[v]=(n,0)
        todo=[v]
        while todo:
            a=todo.pop()
            c,b=coords[a]
            for x,t in adj[a]:
                value=(c,(b+t)%m)
                if coords[x] is None:
                    coords[x]=value
                    todo.append(x)
                else:
                    assert coords[x]==value
        n+=1
    return n,coords

cnt=0
for m,roles,eps,broken in product((2,3,5),permutations("ABCD"),
                    product((0,1),repeat=3),product((0,1),repeat=2)):
    ast,bst,cst=(roles.index(z) for z in "ABC")
    masks={ast:eps[0],bst:eps[1],cst:eps[2]}
    bands=[(2*j,2*j+1,(j+1)%m) for j,scalar in masks.items() if not scalar]
    left=dict(zip((1,3),broken))
    links=[(2*j+1,(2*j+2)%8,0) for j in range(4) if not left.get(j,0)]
    n,c=components(m,bands+links)
    k=sum(broken)
    E=sum(eps)
    assert n==1+k+E
    for j in (bst,cst):
        fixed=len({c[2*j][0],c[2*j+1][0]})
        assert fixed==1+masks[j]
        assert n-fixed==k+E-masks[j]
    cnt+=1

C=list(product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
assert max(z-2*(z+s+q-1)+F('.0054') for z,s,q in C)==F('-.009130')
assert max(z/2-(z+s+q-1) for z,s,q in C)==F('-.007265')
assert max((z+s+q-1)-s+F(".0054") for z,s,q in C)<0
print(f'{cnt} true one-axis (3,2) forest permutations and exact two placement exponents pass')
