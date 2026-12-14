"""All three choices of the small left prime, retaining the ordered factor labels."""
from fractions import Fraction as Q
from itertools import product


def transfers():
    n=0
    for m,y,t,x,d,a,r,q in product((14840,15005),(25995,26005),
            (29995,30005),(14995,15005),(19720,20030),(0,300),
            (0,300),(56240,56250)):
        f=m+y+d-a-q
        h=2*q+f-100000
        z=1800
        assert 4005<=f<=4800 and 16495<=h<=17300
        assert 2*z<f and 3*z<13360 and q+f+z<Q(200000,3)
        assert 8*z<y and 4*z<h and Q(7*y,25)+z<h
        assert 23*z<9*(y-h) and Q(3*z,2)+Q(y,4)<2*q-100000
        assert 2*f+h-y-z<0 and 2*h+z<q
        assert 5*f+8*h-4*q+100000-2*y-z<0
        assert 4*q+5*f+2*y-300000<z
        w=x+t-m
        b=w+6250
        s=d+r
        assert b<=36420 and w+q<100000 and 2*b+s<100000
        assert 2*b+q+2*s<200000
        assert b+q+4*s+Q(700000,96)+Q(4*(25000-s),3)<188000
        n+=1
    print('transfer vertices',n)


def bands():
    cases=hits=forced=0
    for x,y,t,b,a,r in product((14995,15000,15005),(25995,26000,26005),
                (29995,30000,30005),(49995,50000),(0,2,11),(0,3)):
        lo=100000-x-Q(5*y,2)-1+a
        hi=b-t+1-r
        for d in [lo,hi,20000,(lo+hi)/2,(lo+hi)/2+1]:
            h=max(100000-Q(5*y,2)-d+a-1,x+t+d+r-b-1)
            assert t-2*h<=Q(5*y,2)+b-100000-x-a-r+2
            for u in [h,h+Q(1,4),t-h,t-h-Q(1,4),Q(t,2),
                      14840,14987,14988,15000,15012,15013,15165]:
                w=t-u
                m=min(x,u,w)
                keep=all(100000-i-Q(5*y,2)-1<d-a and d+r<b-(x+t-i)+1
                         for i in [x,u,w])
                assert keep==(m>h)==(x>h and h<u<t-h)
                cases+=1
                forced+=int(x>h and not keep)
                if not keep:continue
                assert 2*(x-m)+a+r<x+Q(5*y,2)+b-t-100000+2
                assert Q(59951,4)<u<Q(60049,4)
                assert Q(59951,4)<w<Q(60049,4)
                upper=b+6250+1-y-(b-d)-a
                assert x-m+a+r+upper<=b+6250-y-t+2
                hits+=1
    assert hits and forced
    print('ordered checks, retained, removed by another choice',cases,hits,forced)


def symmetry():
    # Counts an ordered pair twice off the diagonal, once on the diagonal.
    n=0
    for u in range(1,801):
        for b in range(1,17):
            pairs=[(d,u//d) for d in range(b+1,u//(b+1)+1) if u%d==0]
            assert len(pairs)==2*sum(x<y for x,y in pairs)+sum(x==y for x,y in pairs)
            n+=1
    print('pair symmetry',n)


def finite():
    transfers()
    bands()
    symmetry()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(533,'TheThreeSmallFactorsTogether')
