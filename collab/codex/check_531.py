"""The first box after removing two of its three right shapes."""
from fractions import Fraction as Q
from itertools import product


def split():
    d=[]
    for y,u,b,e in product((25995,26005),(14970,15270),(49995,50000),
                           (6245,6250)):
        s=b-u
        q=b+e
        h=y+s+q-100000
        d.append((y+s-q,2*h-s,3*h-2*y))
    assert min(t[0] for t in d)==4475
    assert max(t[1] for t in d)==-460
    assert max(t[2] for t in d)==-155
    print('445 vertices, three limits',len(d),4475,-460,-155)


def row(x,y,t,b,e,d):
    a=1800
    q=b+e
    f=x+y+d-q
    h=2*q+f-100000
    limits=(f-2*a,13360-3*a,13360-f,Q(200000,3)-q-f-a,
            y-8*a,h-4*a,h-Q(7*y,25)-a,9*(y-h)-23*a,
            2*q-100000-Q(3*a,2)-Q(y,4),y+a-2*f-h,q-2*h-a,
            q+Q(y,2)+Q(a,4)-Q(5*f,4)-2*h-25000,
            a+300000-4*q-5*f-2*y)
    assert 4460<=f<=4800 and 16940<=h<=17300 and min(limits)>0
    assert q+f+Q(3*y,2)==x+Q(5*y,2)+d
    v=t+e
    assert t+q<100000 and 2*v+d<100000 and 2*v+q+2*d<200000
    assert v+q+4*d+Q(700000,96)+Q(4*(25000-d),3)<187000
    assert v+d-q==t-(b-d)
    return min(limits)


def boundary():
    cases=0
    margins=[]
    for x,y,t,b,e in product((14995,15005),(25995,26005),(29995,30005),
                              (49995,50000),(6245,6250)):
        l=100000-x-Q(5*y,2)-1
        r=b-t+1
        assert l>=Q(39963,2) and r<=20006
        assert e+r-y+1<=262
        for d in (19720,20030,l,r,20000):
            margins.append(row(x,y,t,b,e,d))
            cases+=1
        for j,v in product((0,290),(29965,30280)):
            h=y+v+j+b+e-100000
            assert 2*h<v+j and 3*h<2*y
    print('band checks, smallest other dilation margin in 1e-5',
          cases,min(margins))


def witness():
    x,y,t,b,e,d=15000,26000,30000,50000,6250,20000
    assert x+Q(5*y,2)+d==100000 and d==b-t
    assert 2*29000+(b-d)+2*(b+e)-200000==500
    assert y+(b-d)-(b+e)==-250
    assert row(x,y,t,b,e,d)>0
    print('central endpoint still on both equalities')


def finite():
    split()
    boundary()
    witness()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(531,'OneRightPairRemains')
