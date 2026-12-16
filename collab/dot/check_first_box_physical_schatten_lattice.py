from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd

tests = {'ratio':0, 'primitive':0, 'stack':0, 'graphs':0}

def shortest(u,p,q):
    return min((max(abs(a),abs(b)),a,b)
               for a,b in product(range(-u,u+1),repeat=2)
               if (a or b) and (a*q-b*p)%u==0)

def check_ratios():
    u,r=11,17
    ps=[19,23,29,31,37,41]
    D=u*r
    for p,q in product(ps,repeat=2):
        if p==q: continue
        L,a,b=shortest(u,p,q)
        M,e,f=shortest(r,p,q)
        assert 0<L<u and 0<M<r
        assert all((a%u,b%u,e%r,f%r))
        su=a*pow(b,-1,u)%u
        sr=e*pow(f,-1,r)%r
        assert su==p*pow(q,-1,u)%u and sr==p*pow(q,-1,r)%r
        h=(su*r*pow(r,-1,u)+sr*u*pow(u,-1,r))%D
        assert (p-h*q)%D==0
        tests['ratio']+=1

def check_primitive():
    for D in [17,23,47,11*17,13*19]:
        for S in [4,7,12,28]:
            for ratio in range(D):
                pp=[(a,b) for b in range(1,S+1)
                    for a in range((ratio*b)%D,S+1,D) if a>0 and gcd(a,b)==1]
                assert all((a-ratio*b)%D==0 for a,b in pp)
                assert len(pp) <= 4*(1+S*S/D)
                if 2*S*S<D and pp:
                    # No two independent vectors: their determinant is nonzero mod size only.
                    a,b=pp[0]
                    assert all(a*y-b*x==0 for x,y in pp)
                    assert len(pp)==1
                tests['primitive']+=1

def check_stacks():
    u,r=7,11
    ps=[13,17,19,23,29]
    H=3
    for p,q in product(ps,repeat=2):
        if p==q: continue
        zs={(a,b):(a*pow(p,-1,u)-b*pow(q,-1,u))%u
                      for a,b in product(range(-H,H+1),repeat=2) if a and b}
        zs={(a,b):(s,(a*pow(p,-1,r)-b*pow(q,-1,r))%r)
           for (a,b),s in zs.items()}
        M=Counter(zs.values())
        labels_u=defaultdict(list)
        labels_r=defaultdict(list)
        for ab,(s,t) in zs.items():
            labels_u[s].append(ab)
            labels_r[t].append(ab)
        for v,w,first,second,flip in [(u,r,labels_u,labels_r,False),
                                     (r,u,labels_r,labels_u,True)]:
            diff={(da,db) for da,db in product(range(-2*H,2*H+1),repeat=2)
                  if (da*q-db*p)%w==0}
            for i in range(v):
                if flip:
                    row=sum(M[t,i]*M[t,j] for j in range(v) for t in range(w))
                else:
                    row=sum(M[i,t]*M[j,t] for j in range(v) for t in range(w))
                exact=sum(len(second[zs[ab][0 if flip else 1]]) for ab in first[i])
                assert row==exact
                for a,b in first[i]:
                    for aa,bb in second[zs[(a,b)][0 if flip else 1]]:
                        assert (aa-a,bb-b) in diff
                assert row <= len(first[i])*len(diff)
                tests['stack']+=1

def check_graphs():
    got=Counter()
    edges=list(combinations(range(4),2))
    for a,b,d in product(range(6), repeat=3):
        n=Counter(v for e in (edges[a],edges[b],edges[d]) for v in e)
        typ=tuple(sorted(n.get(v,0) for v in range(4)))
        if max(typ)>2:
            continue
        if len({a,b,d})==2:
            assert typ==(1,1,2,2)
            got['double+single']+=1
        elif typ==(0,2,2,2):
            assert len({a,b,d})==3
            got['triangle']+=1
        else:
            assert typ==(1,1,2,2) and len({a,b,d})==3
            got['path']+=1
        tests['graphs']+=1
    assert set(got)=={'double+single','triangle','path'}

if __name__ == '__main__':
    check_ratios()
    check_primitive()
    check_stacks()
    check_graphs()
    powers=[2*(z+s+q-1)-s
            for z,s,q in product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),
                                 (F('.5624'),F('.5625')))]
    rss=[2*(z+s+q-1)-z
            for z,s,q in product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),
                                 (F('.5624'),F('.5625')))]
    assert max(powers)==F('.005285')<F('.016')
    assert min(rss)>0
    print(tests, 'stack maximum power:',float(max(powers)))

