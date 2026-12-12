"""Independent exact local calculations for 010 and 011."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb


def local(ct):
    def conv(f, g):
        return [sum(f[i]*g[j-i] for i in range(j+1)) for j in range(min(len(f),len(g)))]
    for alpha, beta in product(range(-3,4),repeat=2):
        d = alpha*beta
        tr = alpha+beta
        coef = [1, tr]
        for _ in range(22):
            coef.append(tr*coef[-1]-d*coef[-2])
        # Coefficients of L_p^3 and the tau_3-weighted Hecke series.
        cube = conv(coef, conv(coef,coef))
        lin = [comb(j+2,2)*a for j,a in enumerate(coef)]
        euler = [1,0,-3*d,d*tr]+[0]*20
        assert conv(cube,euler) == lin
        inv = [1]
        for j in range(1,len(coef)):
            inv.append(-sum(inv[i]*euler[j-i] for i in range(j)))
        assert conv(lin,inv) == cube
        ct["010 local Euler output and inverse"] += len(cube)


def first_switch(ct):
    # Exponents in a common independent base.
    for x,v in product(range(9), range(9)):
        q,V=Q(x,8),Q(v,8)
        tgt = max(71*q/64+5*V,3*q/4+11*V)
        for N in (Q(0),3*q/2+3*V):
            assert max(q,N)-25*q/64 <= tgt
            assert q+7*V/2 <= tgt
            for z in (-q/2,Q(0),V,2*V,2+2*V):
                L=N-q-z
                if L<0:
                    continue
                if z<=0:
                    assert 25*z/32+3*L/2<=tgt
                    assert 25*z/32+max(N-q,q+z)<=tgt
                if z>=0:
                    a=7*V/2-z
                    assert a+3*L/2+3*max(z,2*V)/2<=tgt
                    assert a+max(N-q,q+z)<=tgt
                ct["010 first switch exponents"] += 1


def second_switch(ct):
    for z in [Q(i,190) for i in range(-1900,191)]+[Q(3,19)]:
        l, v = 1-z,max(Q(0),z)/2
        for k in (3,4):
            # Newform + continuous estimate against the unswitched convexity bound.
            continuous = (k-1)*l/2+(k+1)*v
            cusp = max(71*l/64+5*v,3*l/4+11*v)+(k-3)*(l/2+v)
            assert continuous<=cusp
            convex = Q(k,2)*l+k*v
            cost=min(convex,cusp)+(-z if z>=0 else 10*z)
            assert cost <= Q(k,2)-Q(3,19)
            if z==Q(3,19):
                assert cost==Q(k,2)-Q(3,19)
            ct["010 second switch exponents"] += 1


def boxes(ct):
    # Only positive integral points on 1/1000 and independent perturbations.
    for h in (2,3):
        for u,s in product(range(434,515),range(126,301)):
            if h == 2:
                top = u>=500 and s*2>=1000-u
                bot = u<=500 and 2*s>=3*u-1000
                ok=(top or bot) and s*2<=u
            else:
                top = u>=500 and 3*s<=5*u-2000
                bot = u<=500 and 3*s<=1000-u
                ok=(top or bot) and 3*s>=u
            if not ok:
                continue
            n,S=Q(u,1000),Q(s,1000)
            e, p=Q(1,16), Q(111,256)
            t=S+(h-2)*e
            diag = 3*n-1-p+2*e-t
            lam = Q(7,192)+Q(2,3)*max(Q(0),Q(1,4)-t)
            exp = n+e+3*t/2+lam-1
            assert Q(3,2)*(n+e)-1<=-Q(541,4000)
            if h==2:
                assert diag<=-Q(307,32000) and exp<=-Q(37,24000)
            else:
                assert diag<=-Q(41,96000) and exp<=-Q(199,24000)
            ct["011 admissible slot and sum pairs"] += 1
    for u in range(1260,5626):
        s=Q(u,10000)
        t=s+Q(1,16)
        exp = 39*t/64-s+Q(7,384)-max(0,Q(1,2)-2*t)*Q(1,12)
        assert exp<=-Q(1211,384000)
        ct["011 repeated prime exponents"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    counts = Counter()
    for check in (local, first_switch, second_switch, boxes):
        check(counts)
    for name, count in counts.items():
        assert count > 0
        print(name, count)
