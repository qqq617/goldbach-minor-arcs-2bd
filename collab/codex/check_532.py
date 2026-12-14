"""Three independent right truncations after treating the two extra shapes."""
from itertools import product
from fractions import Fraction as Q
from check_446 import marker_check


def intervals():
    triplets=extra=0
    for x,y,t,d,b,e in product((14995,15005),(25995,26005),(29995,30005),
                              (19720,20030),(49995,50000),(6245,6250)):
        q=b+e
        for a,r,j in ((0,0,0),(300,0,0),(0,300,0),(0,0,300)):
            f=x+y+d-a-q
            h=2*q+f-100000
            z=1800
            assert 4160<=f<=4800 and 16640<=h<=17300
            assert 2*z<f and 3*z<13360 and q+f+z<Q(200000,3)
            assert 8*z<y and 4*z<h and Q(7*y,25)+z<h
            assert 23*z<9*(y-h) and Q(3*z,2)+Q(y,4)<2*q-100000
            assert 2*f+h-y-z<0 and 2*h+z<q
            assert 5*f+8*h-4*q+100000-2*y-z<0
            assert 4*q+5*f+2*y-300000<z
            assert q+f+Q(3*y,2)==x+Q(5*y,2)+d-a
            u=t+e
            s=d+r
            assert t+q<100000 and 2*u+s<100000 and 2*u+q+2*s<200000
            assert u+q+4*s+Q(700000,96)+Q(4*(25000-s),3)<188000
            v=b-d
            k=y+v+a+j+q-100000
            assert 2*k<v+a+j and 3*k<2*y
            triplets+=1
        for total in (300,313,3000):
            f=y+t+total-q
            assert 40<=f<=2770 and marker_check(y,f,q)>=0
            extra+=1
    print('right transfers, extra tags',triplets,extra)


def projection():
    n=0
    for x,y,t,b,e in product((14995,15005),(25995,26005),(29995,30005),
                              (49995,50000),(6245,6250)):
        lo=100000-x-Q(5*y,2)-1
        hi=b-t+1
        assert hi-lo<=Q(49,2)
        for d in [lo,hi,Q(20000),(lo+hi)/2]:
            if not lo<=d<=hi:continue
            v=b-d
            bound=b+e-y-v+1
            assert bound+hi-d<=262
            for a,r in product((0,(d-lo)/2,d-lo),(0,(hi-d)/2,hi-d)):
                assert a+r<=Q(49,2)
                for j in [0,(bound-a)/2,bound-a]:
                    if j<0:continue
                    assert a<25 and r<25 and j<263
                    assert b+e-a-r-j>=55988
                    n+=1
    print('boundary projections',n)


def signed():
    n=0
    for p,q,r,s in product(range(-4,5),repeat=4):
        assert Q(2*(p+q+r)-4*q-4*r-s,2)==p-q-r-Q(s,2)
        n+=1
    print('sign tests',n)


def finite():
    intervals()
    projection()
    signed()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(532,'ThreeIndependentRightCutoffs')
