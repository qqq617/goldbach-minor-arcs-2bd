from cmath import exp
from fractions import Fraction as F
from itertools import combinations,product
from math import pi,log

def gap(a,r):
    a%=r
    return min(a,r-a)

def check():
    ident,nonzero,gram=0,0,0
    A=5
    for u,r in ((7,11),(11,13),(13,17),(17,19),(19,23)):
        delta=2
        for ell in range(1,u):
            gds=[(g,u-ell*g) for g in range(1,min(u,7)) if (u-ell*g) % r]
            for mode in ('literal','reciprocal'):
                vals = [A*g*pow(d,-1,r)%r if mode=='literal' else (u*pow(g,-1,r)-ell)%r for g,d in gds]
                edges=set()
                for (i,(g,d)),(k,(gp,dp)) in combinations(enumerate(gds),2):
                    for j in range(-delta,delta+1):
                        m=A*u*(g-gp)-j*d*dp if mode=='literal' else u*(gp-g)-j*g*gp
                        assert m!=0
                        nonzero+=1
                        assert ((vals[i]-vals[k]-j)%r==0)==(m%r==0)
                        ident+=1
                        if m%r==0:
                            edges.update((i,k))
                keep=[y for i,y in enumerate(vals) if i not in edges]
                assert not any(gap(a-b,r)<=delta for a,b in combinations(keep,2))
                for a,K in product(range(r),(1,2,4)):
                    # Arbitrary complex weights and cyclic frequency intervals.
                    ww=[complex(1+g%2,-.4*g) for g in range(len(keep))]
                    mass=sum(abs(w)**2 for w in ww)
                    lhs=sum(abs(sum(w*exp(-2j*pi*b*y/r) for w,y in zip(ww,keep)))**2 for b in range(a,a+K))
                    # Valid Schur constant using Dirichlet-kernel bound and
                    # at most two points per bin of length delta in each direction.
                    assert lhs <= (K+4*r/delta*(1+log(r)))*mass+1e-9
                    Pn=[sum(w*exp(-2j*pi*b*y/r) for w,y in zip(ww,keep)) for b in range(a,a+K)]
                    PX=[sum(v*exp(2j*pi*b*y/r) for v,b in zip(Pn,range(a,a+K)))/r for y in range(r)]
                    assert abs(sum(abs(x)**2 for x in PX)-lhs/r)<1e-8
                    gram+=1
    return ident,nonzero,gram

def corners():
    out=[[],[]]
    for z,s,q in product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),(F(".5624"),F(".5625"))):
        f,h=z+s-q,z+s+q-1
        out[0].append(F(".26")+f+2*h-2*s)
        out[1].append(F(".2948")+2*h-2*s)
    hi=tuple(map(max,out))
    assert hi==(F("-.007165"),F("-.0001"))
    return [str(x) for x in hi]

if __name__=="__main__":
    print("gap CRTs, nonzero numerators, interval Parseval checks:",check())
    print("exact corners:",corners())
