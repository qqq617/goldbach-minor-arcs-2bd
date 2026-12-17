"""One-axis endpoint graph and exact mixed-cap scale-corner checks."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product

cases = Counter()
for kind in ("disjoint", "adjacent"):
    if kind=="disjoint":
        allroles=[(tuple("p" if x in fixed else "q" for x in range(4)),range(4))
                  for fixed in combinations(range(4),2)]
    else:
        caps={"A":"p","B":"pq","C":"q","D":""}
        allroles=[(tuple(caps[x] for x in order),[order.index(x) for x in "ACD"])
                  for order in permutations("ABCD")]
    for roles, anchors in allroles:
        slots=[(i,p) for i in range(4) for p in roles[i]]
        for flags in product((0,1),repeat=4):
            bands=[[p for (i,p),b in zip(slots,flags) if i==j and b] for j in range(4)]
            for ranks in product((0,1),repeat=2):
                # Endpoint k is attached to its corner, connection j joins
                # 2j+1 to 2j+2 mod 8. Right connections j=0,2 never break.
                reps=list(range(8))
                for j in range(4):
                    if j%2==0 or not ranks[j//2]:
                        reps[2*j+1]=(2*j+2)%8
                for a in anchors:
                    assert len(bands[a])<=1
                    x,y=reps[2*a:2*a+2]
                    graph=defaultdict(list)
                    for j in range(4):
                        if j==a or not bands[j]:
                            continue
                        v,w=reps[2*j:2*j+2]
                        graph[v].append((w,bands[j]))
                        graph[w].append((v,bands[j]))
                    seen=set()
                    def dfs(v,parent,steps):
                        assert v not in seen
                        seen.add(v)
                        if v==y:
                            paths.append(steps)
                        for w,ss in graph[v]:
                            if w!=parent:
                                dfs(w,v,steps+[ss])
                    paths=[]
                    dfs(x,-1,[])
                    if not paths:
                        cases[kind,"forest"]+=1
                        continue
                    assert len(paths)==1 and not any(ranks)
                    path,=paths
                    assert len(path)==3 and set(sum(path,[]))=={"p","q"}
                    double=[j for j in range(3) if len(path[j])==2]
                    if double:
                        assert kind=="adjacent" and not roles[a] and len(double)==1
                        cases[kind,"double-middle" if double==[1] else "double-end"]+=1
                    else:
                        assert any(path[j]!=path[j+1] for j in range(2))
                        cases[kind,"single"]+=1
assert sum(cases.values())==6144
assert set(cases)=={("adjacent","forest"),("adjacent","single"),
                    ("adjacent","double-middle"),("adjacent","double-end"),
                    ("disjoint","forest"),("disjoint","single")}
costs=[[],[],[]]
for z,s,q in product(map(F,(".28995",".29005")),
                     map(F,(".29989",".300185")),
                     map(F,(".5624",".5625"))):
    h=z+s+q-1
    h0=h-F(".0027")
    assert z<2*h0 and 2*h>s
    costs[0].append(s-z)
    costs[1].append(2*h-z)
    costs[2].append(h-h0+s-z)
assert tuple(map(max,costs))==tuple(map(F,(".010235",".015420",".012935")))
print("6,144 full-u rank/anchor charts",dict(cases),"and exact mixed-cap costs pass")
