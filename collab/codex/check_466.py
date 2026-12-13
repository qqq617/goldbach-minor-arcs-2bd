"""Local factors, conductor ratios, and powers in 466. Integer arithmetic only."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def finite():
    deg=changes=0
    for m,n,h in product(range(2,23),range(23),range(3)):
        if m>max(2,n) or n>max(m,2) or h>2-min(n,2):continue
        assert 0<=m-n-h<=2
        deg+=1
        changes+=int(h+n<m)
    theta=Q(7,64)
    n=0
    for s in (24,32,40,64):
        for p in range(1,s//8+1):
            assert 2*theta*s+2*(1-2*theta)*p<=3*Q(p,2)+Q(s,4)
            for k,c,y,t in product(range(3),range(4),range(-12,1),range(1,65,7)):
                z=-k*p
                cc=c*p
                if y+z+t<cc:continue
                l=(2*theta-1)*cc-2*theta*y+s+cc-t-z
                r=2*theta*s+(1-2*theta)*(s-t+2*p)
                assert l<=r
                n+=1
    phases=layers=0
    for b,s in product((3,5,7),(11,13)):
        for d,v,u,r,e,c in product((1,2,5),(1,2),range(1,9),range(-9,10),(1,b,b*b),(1,b,b**2)):
            if gcd(d*v*u*r,b*s)>1:continue
            old=(d*u*pow(b*v*r,-1,s))%s
            new=c*pow(e*old,-1,s)
            w=b*v*c*pow(d*e,-1,s)
            assert (new-w*r*pow(u,-1,s))%s==0
            phases+=1
    for P,bb in ((2,(3,)),(4,(5,7)),(10,(11,13,17,19)),(20,(23,29,31,37))):
        for L in range(1,6000,29):
            num=sum(2*L//(b*b)-L//(b*b) for b in bb)
            assert num*P<=2*L
            layers+=1
    print('local counts',deg,'drops',changes,'block inequalities',n,
          'phases',phases,'level blocks',layers)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(466,'DilationConductorDrop')
