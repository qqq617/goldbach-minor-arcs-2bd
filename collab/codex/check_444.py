"""Endpoint tests for the two complementary sums in 444."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from check_418 import DEN,sample
from check_441 import direct,passed

L=Q('.00015')
H=Q('.9998')
K=Q('.7498')


def last(s,q,f):
    return (H-3*f-2*q+s,K-q-5*f/4-s/2,H-q-f-3*s/2)


def bounds(pt):
    x,y,z,w,p,e=pt
    q=p+e
    X,Y=sorted([z,x+y],reverse=True)
    n=q+Q('.0002')-X
    s0=min(n,Q('.2774'),w-Q('.13938'))
    j0=min(y,p/3)-Q('.0005')

    def hi(t):
        return min((H-3*t+p-2*e)/2,(K-5*t/4+p/4-e)*4/7,
                   (H-t-e)*2/5)
    condition=[w/2+X-p-L,hi(X)+Y-p-L]
    if s0<=hi(X):
        yield "X",condition[:1]
    if s0<=hi(Y):
        yield "XY",condition
    if s0<=hi(Y):
        return
    lo=max(w/2,hi(Y))
    u=w-lo
    a=condition+list(last(u,q,u-j0))+list(last(s0,q,2*s0-w-e+L))
    for t in (x,y):
        b=a+[t+2*lo-p-2*e-2*L]+list(last(s0,q,t+s0-e-X+L))
        b.extend([H-2*(X+e)-p/2,Q('.995')-X-e-q])
        yield "y" if t==y else "x",b


def covers(pt):
    if pt[3]<Q('.3746'):
        return False
    return any(min(row)>=0 for name,row in bounds(pt))


def box():
    mid=(1445,1466,3040,4049,4981,592)
    for delta in product((-5,5), repeat=6):
        yield tuple(Q(u+v,10000) for u,v in zip(mid,delta))


def box_row(pt):
    x,y,z,w,p,e=pt
    q=p+e
    v=q+Q('.0002')-z
    u=Q('.25')
    t=Q('.22')
    return ([w/2+z-p-L,t+x+y-p-L]+list(last(t,q,t+z-p))+
            list(last(u,q,u+x+y-p))+list(last(w-u,q,w-u-y+Q('.0005')))+
            list(last(v,q,2*v-w-e+L))+list(last(v,q,y+v-e-z+L))+
            [y+2*u-p-2*e-2*L,H-2*(z+e)-p/2,Q('.995')-z-e-q])


def finite():
    rows=[box_row(pt) for pt in box()]
    assert all(min(r)>=0 for r in rows)
    assert all(covers(pt) for pt in box())
    for i,pt in enumerate(((1445,1466,3040,4049,4981,592),
                           (1500,1500,2900,4100,5000,625))):
        assert covers(tuple(Q(u,10000) for u in pt))==(i==0)
    print('lower margins', [round(float(min(r)),9) for r in zip(*rows)])
    for seed in (31,47):
        counts=Counter()
        for pt in sample(seed,5000):
            if pt[3]*10000<3746*DEN or direct(pt) or passed(pt):
                continue
            qq=tuple(Q(i,DEN) for i in pt)
            counts['long']+=1
            counts['matched']+=covers(qq)
        print(seed,dict(counts))
        assert (counts['long'],counts['matched'])=={31:(23,14),47:(27,16)}[seed]


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(444,'TwoComplementarySums')
