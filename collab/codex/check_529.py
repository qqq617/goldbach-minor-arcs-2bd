"""A prescribed residue on only one divisor of the inner denominator."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd


def positions():
    labels=[(p,r,p*r) for p in range(11,24) for r in range(2,12)
            if 40<=p*r<80]
    rows=loose=common=equal=0
    for g in range(1,9):
        for p,r,s in labels:
            for p2,r2,t in labels:
                if gcd(g,s*t)!=1 or (p-p2)%g:continue
                rows+=1
                loose+=int((s-t)%g!=0)
                m=gcd(s,t)
                common+=int(m>1)
                equal+=int(p==p2)
                assert p!=p2 or m>=p
                assert s*t//m==m*(s//m)*(t//m)
                if p!=p2:
                    assert abs(p-p2)//g>=1
    assert min(loose,equal,common)>0
    print('positions, fail full congruence, common divisor, equal mark',
          rows,loose,common,equal)


def double():
    phases=zero=pairs=0
    for s,t in product(range(6,19),repeat=2):
        m=gcd(s,t)
        u,v=s//m,t//m
        q=m*u*v
        H=4
        freq=Counter(a*v-b*u for a in range(-H,H+1) if a
                     for b in range(-H,H+1) if b)
        assert freq[0]==2*(H//max(u,v))
        zero+=freq[0]
        assert max(freq.values())<=1+2*H//max(u,v)
        for c in range(2,25):
            if gcd(c,q)>1:continue
            i,j,k=(pow(z,-1,c) for z in (s,t,q))
            for a,b in product([-4,-3,-1,1,2,4],repeat=2):
                assert (a*i-b*j-k*(a*v-b*u))%c==0
                phases+=1
        for height in range(1,1+2*H*max(u,v)):
            size=sum(z*z for k,z in freq.items() if 0<abs(k)<=height)
            bound=(1+Q(2*H,max(u,v)))*(2*H)*(1+Q(2*height,u))
            assert size<=bound
            pairs+=1
    print('inverse phases, zero differences, short second moments',phases,zero,pairs)


def ratios():
    n=0
    for d,s,g,h,m in product(range(1,7),repeat=5):
        c=d*s
        target=Q(d*d*s**3,g)
        assert g*c*d*s*h/target==Q(g*g*h,s)
        assert d*s*s*h*h/target==Q(g*h*h,c)
        assert (s*s*d*s*h/target)**2*s*h==Q(g*g*h**3*s,d*d)
        if g*g<=m:
            assert (Q(g*s*s,m))**2*m<=s**4
        n+=1
    print('normalizations',n)


def finite():
    positions()
    double()
    ratios()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(529,'MarkedPartOfAnInnerProduct')
