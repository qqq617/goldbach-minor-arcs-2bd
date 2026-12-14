"""Sample columns after deleting repeated residues."""
from collections import Counter,defaultdict
from itertools import product
from math import gcd


def samples(u,r,P,F,signed=True):
    assert 2*P<u<r and P*F+u<r and F<u
    for l in range(-P if signed else 1,P+1):
        if not l:
            continue
        for g in range(1,F+1):
            d=u-l*g
            assert d and gcd(g,d)==1
            a,b=-pow(l,-1,u)%u,g*pow(d,-1,r)%r
            assert a==g*pow(d,-1,u)%u
            assert (pow(b,-1,r)+l-u*pow(g,-1,r))%r==0
            yield l,g,a,b


def large_boxes():
    for u in (23,29,31,37,41,43):
        for r in (89,97,101,103,107,109,113):
            yield u,r,9,5


def small_boxes():
    for u in (11,13,17,19):
        for r in (31,37,41,43):
            yield u,r,4,2


def finite():
    n=D=K=R=0
    witnesses=defaultdict(set)
    for u,r,P,F in large_boxes():
        points=list(samples(u,r,P,F))
        assert len(set((a,b) for l,g,a,b in points))==len(points)
        count=Counter(b for l,g,a,b in points)
        good=[x for x in points if count[x[-1]]==1]
        n+=len(points)
        D+=len(points)-len(good)
        K+=len(good)
        for (l,g,a,b),(m,h,c,e) in product(points,repeat=2):
            if b!=e or (l,g)==(m,h):
                continue
            delta=u*(g-h)+(l-m)*g*h
            assert delta and delta%r==0
            witnesses[u,l,g,m,h].add(r)
        f=[complex((j+2*u)%7,j%11) for j in range(r)]
        z=defaultdict(complex)
        for l,g,a,b in good:
            z[a]+=f[b]*(1j)**(l+g)
        assert sum(abs(t)**2 for t in z.values())<=F*sum(abs(t)**2 for t in f)+1.e-8
        R+=len(z)
    assert max(map(len,witnesses.values()))<=1
    print('sample, deleted, surviving, occupied rows, collision witnesses',n,D,K,R,len(witnesses))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(574,'DeletingRepeatedSampleColumns')
