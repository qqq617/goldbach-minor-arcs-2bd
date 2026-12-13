"""Finite arithmetic and Fourier model for the three cutoffs in 422."""
from cmath import exp, pi
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
from check_419 import exps


def e(a,m):
    return exp(2j*pi*(a%m)/m)


def check_crt(stats):
    for u,c in product((3,5,7,11),range(3,18)):
        if gcd(u,c)>1:
            continue
        U,C=pow(u,-1,c),pow(c,-1,u)
        n,r=divmod(u*U+c*C-1,u*c)
        assert r==0
        m=u*c
        for j in (-13,-2,0,1,14,2*u):
            a=(j+1)*32
            kl=sum(e(a*U*pow(x,-1,c)+j*x,c) for x in range(1,c) if gcd(x,c)==1)
            for b in range(u):
                z=0j
                for d in range(m):
                    if gcd(d,c)>1:
                        continue
                    left=j*d-b*C*d*c
                    right=(j-b)*C*d*c+j*U*d*u
                    assert left==right-m*j*d*n
                    assert (C*c-1)%u==0 and (U*u-1)%c==0
                    z+=e(left,m)*e(a*pow(d,-1,c),c)
                    stats['crt']+=1
                assert abs(z-u*kl*(j%u==b))<1e-9
                stats['kloosterman']+=1
                stats['nonunit']+=gcd(a,c)>1


def fourier(stats):
    # Test both cutoffs at once by inverse Fourier transform on Z/(u c).
    for u,c in product((5,7,11),range(4,15)):
        if gcd(c,u)>1:
            continue
        U,C=pow(u,-1,c),pow(c,-1,u)
        m=u*c
        for B in ({0},{0,1,u-1},{2,3}):
            vals=[int(d%u==0)-sum(e(-b*C*d,u) for b in B)/u for d in range(m)]
            for a in (4,-13):
                weights=[max(0,1-abs(d-0.37*m)/5) for d in range(m)]
                hat=[sum(weights[d]*e(-j*d,m) for d in range(m)) for j in range(m)]
                chi=[max(0,min(1,2-min(j,m-j)/4)) for j in range(m)]
                def physical(w):
                    return sum(w[d]*vals[d]*e(a*pow(d,-1,c),c)
                               for d in range(m) if gcd(d,c)==1)
                def completed(f):
                    return sum(f[j]*sum(e(a*U*pow(x,-1,c)+j*x,c)
                               for x in range(1,c) if gcd(x,c)==1)
                               for j in range(m) if j%u not in B)/m
                assert abs(physical(weights)-completed(hat))<1e-9
                high=[h*(1-t) for h,t in zip(hat,chi)]
                low=[sum(hat[j]*chi[j]*e(d*j,m) for j in range(m))/m for d in range(m)]
                assert abs(physical(weights)-physical(low)-completed(high))<1e-9
                stats['joint']+=1
    for v in (7,11,13,17):
        for c in range(3,70):
            P=sum(max(0,min(1,2-abs(h)/2))*e(h*c,v) for h in range(-4,5))/v
            high=sum((1-max(0,min(1,2-min(h,v-h)/2)))*e(h*c,v)
                     for h in range(v))/v
            assert abs(P+high-int(c%v==0))<1e-10
            stats['v']+=1


def finite():
    stats=Counter()
    check_crt(stats)
    fourier(stats)
    print(stats)
    rows=[]
    delta=Q('.0001')
    for _,_,diag,_,_,d,x,f,h,q,t,v,mu,rho,w,p,e0,g in exps():
        lo=t-h-delta
        assert f-lo==diag+delta
        assert (x+rho+f)-(x+rho+lo)==f-lo
        rows.append((lo,f-rho,f-lo))
    assert len(rows)==32
    assert [fn(col) for fn,col in zip((min,max,max),zip(*rows))]==[
        Q('.02485'),Q('-.02246'),Q('.01518')]
    assert Q('.23')+Q('.0625')+Q('.025')-delta==Q('.3174')
    assert Q('.23')+Q('.0625')+Q('.04')==Q('.3325')
    print('32 rational vertices checked')


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(422,'SectorProjections')
