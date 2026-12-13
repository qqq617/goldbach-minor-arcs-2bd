"""Check finite Fourier signs, dual twists, normalization, and the 421 box."""
from cmath import exp, pi
from collections import Counter
from itertools import product
from math import gcd, sqrt
from check_419 import exps
from fractions import Fraction as Q


def costs(top=510):
    for E,B,diag,_,_,d,x,f,h,q,t,v,m,rho,w,p,e,g in exps(top):
        theta=Q(7,64)
        zero=t+h-d-x
        same=f+h-d+Q(1,4)-x/2
        base=Q(1,4)+x/2-d
        assert E==base+max(Q(0),v-2*x/7)/2
        yield E,base,zero,same,x/7-v,v-x/2,2*theta*(x+h)-h,f-x,5*f-x, h-t+Q('.0248'), v-6*x/17,diag


def width_costs():
    for E,B,z,t1,vv,d,x,f,h,q,t,v,m,rho,w,p,e,g in exps(600):
        theta=Q(7,64)
        whole=E-(Q(1,2)-theta)*f
        same=h-d+Q(1,4)-x/2+theta*f
        yield whole,same,whole+z,t+h-x-d,v-x/2,x/7-v,2*theta*(x+h)-h,f-x,5*f-x,E


def phase_checks(stats):
    def e(x):
        return exp(2j*pi*x)
    # The interval need not start at an integer. Take a finite Fourier
    # transform of the periodized d weight with the shift factored out.
    for c in range(3,26):
        for s,t in product((5,7,11),repeat=2):
            if gcd(s*t,c)>1:
                continue
            for slope in (sqrt(2),Q(5,6)):
                S=7
                center=slope*c/S
                weights={d:max(0,1-abs(d-center)/3) for d in range(-4,13)}
                for a,b in ((-2,1),(1,1),(1,3)):
                    k=a*t-b*s if s!=t else a-b
                    if not k:
                        continue
                    q=s*t if s!=t else s
                    first=-32*k*pow(q,-1,c)
                    direct=0j
                    for d,w in weights.items():
                        if not w or gcd(c,d)>1:
                            continue
                        h=-32*(a*pow(d*s,-1,c)-b*pow(d*t,-1,c))
                        assert (first*pow(d,-1,c)-h)%c==0
                        direct+=w*e((h%c)/c)
                        stats['phases']+=1
                    comp=0j
                    for j in range(c):
                        hat=sum(w*e(-j*(d-center)/c) for d,w in weights.items() if w)
                        kl=sum(e(((first*pow(d,-1,c)+j*d)%c)/c)
                               for d in range(1,c) if gcd(d,c)==1)
                        comp+=hat*e(-slope*j/S)*kl/c
                    assert abs(comp-direct)<2e-10
                    stats['completions']+=1
                    stats['shared_A']+=gcd(32,c)>1
    for s,t,v,b in product((17,19,23,29), (17,19,23,29), (1,2,3,6,7,14), range(-5,6)):
        if s==t or not b:
            continue
        x=b*v*pow(t,-1,s)
        assert pow(x*t,-1,s)==pow(b*v,-1,s)
        stats['dual']+=1


def finite():
    counts=Counter()
    phase_checks(counts)
    print(counts)
    rows=list(costs())
    assert len(rows)==32
    assert [max(a) for a in zip(*rows)]==[Q(z) for z in (
        '-187/1400000','-.002355','-.24237','-.032485',
        '-281/8750','-.044845','-.074568125','-.18996','-.02984',
        '-.00015','-.01102','.01508')]
    full=list(width_costs())
    assert len(full)==32
    assert all(isinstance(z,Q) for row in full for z in row)
    assert [max(a) for a in zip(*full)]==[Q(z) for z in (
        '-540329/44800000','-217991/3200000','-.00809171875',
        '-.24147','-.043945','-281/8750','-.073865','-.18996',
        '-.02984','1703/1400000')]
    print('two sets of 32 rational vertices checked, including full width')


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(421,'FixedSector')
