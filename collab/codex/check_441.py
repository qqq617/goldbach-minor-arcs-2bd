"""Exact 441 test on representatives passing the diagnostic screens of 418."""
from fractions import Fraction as Q
from collections import Counter
from check_418 import DEN,sample,candidates,new,right_inside


def dilation(s,n,q,f,lam=Q('.1336')):
    h=2*q+f-1
    z=Q('.0002')
    a=max(z,2*f+h-s+z)
    u=f-a
    r=s+a-h
    hh=h+a
    b0=max(0,(10*s-27*h)/134,(20*s-67*h)/134)
    b1=max(0,Q(71,32)*a-h,2*a-Q(9,16)*r,(hh+5*u+10*r-5*s)/6,
           (hh+2*u+4*r-2*s)/3-max(0,(1+u)/2-2*s))
    base=q+f+3*s/2-1
    costs=( -a,2*a-f,f-lam,3*a-lam,q+f-n-lam,q+f+a-Q(2,3),
            3*a-h,h+a-s,Q(7,32)*(s+h)-h,
            2*f+h-s-a,2*h+a-q,Q(5,4)*f+2*h-q+Q(1,4)-s/2-a/4,
            base+max(0,(1+f)/4-s)+b0,base+max(0,(1+u)/4-s)+b1/2 )
    return a,costs


def direct(pt):
    *_,p,e=pt
    return any(new(s,n-l,p+e) or right_inside(s,n,p+e,n-l)
               for s,n,*_ in candidates(pt) for l in (p,p+e))


def rows(pt):
    *_,p,e=pt
    q=Q(p+e,DEN)
    for s,n,u,i in candidates(pt):
        if 100*s>43*DEN:
            continue
        for l in (p,p+e):
            if n<=l:
                continue
            a,costs=dilation(Q(s,DEN),Q(n,DEN),q,Q(n-l,DEN))
            yield max(costs),a,u,i,l==p,costs


def passed(pt):
    return any(r[0]<=-Q('.0001') for r in rows(pt))


def finite():
    centre=tuple(i*(DEN//10000) for i in (2300,2300,2300,3100,5000,625))
    assert not direct(centre) and passed(centre)
    r=next(r for r in rows(centre) if r[2:5]==((0,3),0,True))
    assert r[1]==Q('.0152')
    print('centre',r[1],*[float(v) for v in r[5][-5:]])
    for seed in (31,47):
        stats=Counter()
        for pt in sample(seed,5000):
            if direct(pt):
                stats['direct']+=1
                continue
            if passed(pt):
                stats['dilated']+=1
                continue
            stats['left']+=1
        print('seed',seed,dict(stats))
        assert stats['direct']=={31:4879,47:4881}[seed]
        assert stats['dilated']=={31:67,47:62}[seed]
    for i in ( (1560,2670,2870,2900,5000,625), (1445,1466,3040,4049,4981,592)):
        pt=tuple(z*(DEN//10000) for z in i)
        assert not direct(pt) and not passed(pt)
        print('test outside',i,'best maximum',float(min(r[0] for r in rows(pt))))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(441,'DilationCriterion')
