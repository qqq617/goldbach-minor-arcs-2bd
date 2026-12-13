"""The new direct test and continuous split windows in 418.

The decimal samples in Claude 086 use four decimal places per coordinate.
The seeded comparison uses Claude 081's order of draws and its filters.
These are diagnostics only, not a definition of the actual remainder.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from random import Random

SAMPLE = [
    (2353, 2438, 2442, 2767, 4995, 522),
    (1706, 2713, 2734, 2846, 4882, 588),
    (1456, 2709, 2817, 3018, 4992, 551),
    (1492, 2733, 2753, 3022, 4999, 617),
    (1564, 2658, 2838, 2941, 4971, 531),
    (1541, 2685, 2730, 3043, 4934, 554),
    (1592, 2651, 2686, 3071, 4963, 419),
    (1776, 2699, 2708, 2817, 4992, 509),
    (1552, 2720, 2764, 2964, 4920, 573),
    (1465, 2711, 2782, 3042, 4939, 575),
    (1551, 2651, 2813, 2985, 4976, 590),
    (1621, 2745, 2791, 2843, 4953, 586),
    (1618, 2691, 2745, 2946, 4986, 560),
    (1540, 2702, 2850, 2908, 4972, 621),
    (1564, 2660, 2717, 3059, 4920, 607),
    (1646, 2693, 2759, 2902, 4881, 624),
    (1669, 2700, 2728, 2903, 4974, 557),
    (1601, 2677, 2784, 2938, 4975, 602),
    (1638, 2682, 2686, 2994, 4935, 475),
    (1533, 2731, 2820, 2916, 4970, 589),
]
DEN = 10**12


def sample(seed, count):
    rng = Random(seed)
    left = count
    while left:
        p = rng.uniform(.4665,.50)
        e = rng.uniform(0,.0625)
        q = p+e
        if not .529 <= q <= .5625:
            continue
        w = rng.uniform(.25,.42)
        z = rng.uniform(.13938,w)
        x = rng.uniform(.13938,z)
        y = 1-x-z-w
        if not .13938 <= x <= y <= z <= w or y > .2774 or w > y+z:
            continue
        if not .512 <= max(x+w,y+z) <= q+.00021 or min(x+w,y+z)>p+.00011:
            continue
        if x<=.14 and 6.5*x+2*p+1.5*e<=1.99972 and 97/14*x+e/2<=.99972:
            continue
        if 6*x+2*q+7/96 < 1.99969:
            continue
        if y+w>=.60 or (w>=.365 and y+w>=q+.0005) or (w>=.375 and x+y>=.355):
            continue
        if w>=.3442 and z<=.265 or any(.3546<=a<=.3746 for a in (x+y,w)):
            continue
        h = q-w
        if z<=.27475 and h>=.10 and q+w<1 and any(
                h+.0002<=b<=.3 and 3*b+h+2*max(0,.25-b)+max(0,b+2*w-1)<=.9998
                for b in (x,y,z,x+e,y+e,z+e)):
            continue
        low,high=sorted([x+y,z])
        if w>=.3746 and 2*w-high+q<=.9995:
            continue
        d=min(y,p/3)-.0005
        a=min(q-w,p-high)+.00015
        v=w-.13938
        if (.3746<=w<=.418 and y+w<=q+.0005 and high<=.3546 and
                2*w-high+p<=.9995 and 2*(high+e)-low+p<=.9995 and
                2*(low+e)+p/2<=.99965 and y+w/2+d>=p+.00015 and
                2*x+3*(a+e)<=.99945 and 2*v+2*p-3*d-e<=.9998 and
                p+2.5*v-d<=.9998 and p+1.75*v-1.25*d-.25*e<=.7498):
            continue
        left-=1
        yield tuple(round(a*DEN) for a in (x,y,z,w,p,e))


def old(s,f,q):
    # 086 (1), in units of 10^-12. All inequalities hereafter are exact.
    h=2*q+f-DEN
    return (1873*10**8<=s<=279*10**9 and 15*10**7<=f<=56*10**9 and
            3*f+2*q-s<=9998*10**8 and 2*(q+f)+3*s<=19996*10**8 and
            4*q+5*f+2*s<=29992*10**8 and q+f<=596*10**9 and
            991*10**8<=h<=172*10**9 and 2*h-q<=-21*10**10 and
            10*s<=27*h and s<=4*h and
            7*DEN//32+2*f+h-2*s<=-2*10**9)


def new(s,f,q):
    h=2*q+f-DEN
    return (15*10**7<=f and 2*f+h-s<=-2*10**8 and
            4*q+5*f+2*s<=29992*10**8 and
            134*(q+f-9998*10**8)+201*s+max(0,10*s-27*h,20*s-67*h)<=0)


def candidates(pt):
    *xs,p,e=pt
    for k in (1,2,3):
        for u in combinations(range(4),k):
            n=sum(xs[i] for i in u)
            if n<p+15*10**7:
                continue
            for i in u:
                yield xs[i],n,u,i


def strict(pt):
    *_,p,e=pt
    return any(old(s,n-l,p+e) for s,n,*_ in candidates(pt) for l in (p,p+e))


def right_inside(s,n,q,f):
    # tau = s + rho in moments/012 (3), rho = q + f - n
    tau=s+q+f-n
    return (15*10**7<=f and 3*(q+f)<=2*DEN-4*10**8 and
            3*f+2*q-tau<=9998*10**8 and 192*(q+f)+288*tau+
            min(7*DEN+128*max(0,DEN//4-tau),
                21*DEN//2+96*max(0,DEN//4-tau))<=192*9998*10**8)


def ceiling_b(s,n,q):
    b=9998*10**8-q
    v=s+q-n
    top=192*b-288*v
    spect=[]
    for a,k in [(7*DEN,128),(21*DEN//2,96)]:
        spect.append(min(Q(top-a,480), Q(top-a-k*(DEN//4-v),480-k)))
    return min(Q(2*DEN-4*10**8-3*q,3),Q(b+s-n,2),max(spect))


def windows(pt,extra=False):
    *_,p,e=pt
    q=p+e
    out=[]
    for s,n,*_ in candidates(pt):
        b=9998*10**8-q
        a=134*b-201*s
        ceiling=min(Q(s+9998*10**8-2*q,3),Q(29992*10**8-4*q-2*s,5),
                    Q(a,134),Q(a-10*s+27*(2*q-DEN),107),Q(a-20*s+67*(2*q-DEN),67))
        if extra:
            ceiling=max(ceiling,ceiling_b(s,n,q))
        lo=max(0,n-p-ceiling)
        hi=min(e,n-p-15*10**7)
        if lo<=hi:
            assert all(new(s,n-p-t,q) or (extra and right_inside(s,n,q,n-p-t)) for t in (lo,hi))
            out.extend([(lo,hi),(e-hi,e-lo)])
    merged=[]
    for lo,hi in sorted(out):
        if merged and lo<=merged[-1][1]:
            merged[-1]=(merged[-1][0],max(hi,merged[-1][1]))
        else:
            merged.append((lo,hi))
    return merged


def classify(pt,extra=False):
    *_,p,e=pt
    intervals=windows(pt,extra)
    direct=any(new(s,n-l,p+e) for s,n,*_ in candidates(pt) for l in (p,p+e))
    if extra:
        direct = direct or any(right_inside(s,n,p+e,n-l) for s,n,*_ in candidates(pt) for l in (p,p+e))
    assert direct==bool(intervals and intervals[0][0]==0)
    if direct:
        return 'direct'
    if not intervals:
        return 'none'
    if any(3*lo<=e<=2*hi for lo,hi in intervals):
        return 'prefix'
    return 'split'


def partitions(n,low=1):
    if not n:
        yield ()
    for j in range(low,n+1):
        for rest in partitions(n-j,j):
            yield (j,)+rest


def finite():
    for row,pt in enumerate(SAMPLE):
        a=tuple(x*10**8 for x in pt)
        assert strict(a) and classify(a)=='direct'
        x,y,z,w,p,e=a
        assert new(y,y+w-p-e,p+e) if row else new(x,x+w-p,p+e)
    for j,pt in enumerate([(2412,2421,2430,2737,4999,390),
                           (2405,2425,2437,2733,4963,404),
                           (1445,1466,3040,4049,4981,592),
                           (1560,2670,2870,2900,5000,625),
                           (2300,2300,2300,3100,5000,625)]):
        a=tuple(x*10**8 for x in pt)
        assert not strict(a)
        assert classify(a,True)==['direct','direct','split','prefix','prefix'][j]
        if j==2:
            assert [(Q(l,DEN),Q(r,DEN)) for l,r in windows(a,True)]==[
                (Q('.00595'),Q('.0267')),(Q('.0325'),Q('.05325'))]
        if j==4:
            assert windows(a)==[(Q(19,3750)*DEN,Q(1723,30000)*DEN)]
    print('086: 20 direct and 5 diagnostics')
    nr=0
    for total in range(3,25):
        for part in partitions(total):
            for a in range(1,total//3+1):
                nr+=1
                if max(part)>total-a:
                    assert total-max(part)<a and sum(t>total-a for t in part)==1
                else:
                    z=next((t for t in part if t>=a),None)
                    if z is None:
                        z=0
                        for t in part:
                            z+=t
                            if z>=a:
                                break
                    assert 2*a<=2*min(z,total-z)<=total
    print(nr,'prefix/large-prime checks')
    for seed,n0,v,w in [(31,4039,[4774,198,28],[4879,118,3]),
                        (47,4080,[4790,188,22],[4881,114,5])]:
        hist=Counter()
        for pt in sample(seed,5000):
            first,second=classify(pt),classify(pt,True)
            hist['old']+=strict(pt)
            hist[0,first]+=1
            hist[1,second]+=1
            assert first!='none' and second!='none'
            assert not strict(pt) or first=='direct'
            assert first!='direct' or second=='direct'
            x,y,z,w1,p,e=pt
            if y>=245*10**9 and y+w1>=p+e+15*10**7:
                assert first=='direct'
            n,s=max((x+w1,x),(y+z,y))
            assert all(new(s,f,p+e) and 0<n-p-f<e for f in (3*10**8,47*10**8))
        assert hist['old']==n0
        for ix,row in enumerate([v,w]):
            assert [hist[ix,i] for i in ('direct','prefix','split')]==row,hist
        print(seed,hist)


if __name__ == '__main__':
    from check_296 import run_lean
    finite()
    run_lean(418,'ShortProductWindows')
