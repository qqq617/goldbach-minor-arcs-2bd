from cmath import exp
from collections import Counter
from itertools import product
from math import gcd,pi


def wave(a,c):
    return exp(2j*pi*(a%c)/c)


def tent(h,m,Z):
    # f has support in 1/2 <= |t| <= 3/2.
    return max(0,1-2*abs(Z*abs(h)-m)/m)


def period(a,m,Z):
    h=a%m
    return tent(h,m,Z)+tent(h-m,m,Z)


def bands(seq):
    out=Counter()
    for d,w in seq.items():
        for p in range(1,d+1):
            if d%p==0:
                out[p]+=w/d
    return out


def finite():
    err=0.
    seen=Counter()
    for Z,A,k,Q in product((36,58,95),(6,12),(-1,3),(35,55)):
        C={c:c*(c-4)/13 for c in range(8,17)}
        D={d:d-3.2 for d in range(5,11)}
        original=sum(w*u/(c*d)*wave(A*k*x,c)*period(Q*d*x,c,Z/d)
                     for c,w in C.items() for d,u in D.items() for x in range(c))
        out=0j
        for r,w in bands(C).items():
            for p,u in bands(D).items():
                counts=Counter()
                for a,b in product(range(r),range(p)):
                    if gcd(a,r)!=1 or gcd(b,p)!=1:
                        continue
                    H=(Q*a*p+b*r)%(r*p)
                    if H*2>r*p:
                        H-=r*p
                    counts[H]+=1
                    assert H%gcd(r,p)==H%gcd(r,Q)==0
                    t=tent(H,r*p,Z)
                    if t:
                        assert H and 2*Z<=3*r*p and 2*Z*abs(H)<=3*r*p
                        assert 2*Z*gcd(r,Q)<=3*r*p
                        seen['survive']+=1
                        seen['common']+=int(gcd(r,p)>1)
                        out+=w*u*wave(A*k*a,r)*t
                    elif 3*r*p<2*Z:
                        seen['short']+=1
                    elif not H:
                        seen['zero']+=1
                assert all(i<=gcd(r,p)*gcd(r,Q) for i in counts.values())
        err=max(err,abs(original-out)*Z)
    print('counts, absolute error',dict(seen),err)
    assert err<1.e-8 and min(seen.values())>0
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        f=z+s-q
        for k,g in product((0,118000),(0,f)):
            m=z+s+z-g
            assert m-(z+s)==z-g and m-(k+z)==z+s-k-g
            assert s-k-g>=154055
    print('center thresholds',5900-1180-275,2900-275)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(555,'TwoSimultaneousDenominatorCutoffs')
