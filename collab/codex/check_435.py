"""Check the collision count and the switched-level scale bounds in 435."""
from collections import Counter
from cmath import exp,pi
from fractions import Fraction as Q
from itertools import product
from math import gcd


def finite():
    rows=bad=coll=pairs=large=small=transfer=0
    for s,b,R,u in product((11,17,23,31,43),(1,2,3,5),(1,2,3),(1,3,7,12)):
        if R*R>s:
            continue
        q=b*s
        rlist=[r for r in range(-R,R+1) if gcd(q,r)==1]
        for d in (1,2,b,2*b):
            if d%s==0:
                continue
            cols=[(a,r,d*a*pow(r,-1,q)%q) for a in range(u,2*u) if a%s for r in rlist]
            cnt=Counter(z for a,r,z in cols)
            sq=sum(n*n for n in cnt.values())
            eres=sum(abs(sum(exp(2j*pi*(z*m%q)/q)*n for z,n in cnt.items()))**2 for m in range(q))
            assert abs(eres-q*sq)<=1e-7*max(1,q*sq)
            test=0
            for a,r,z in cols:
                for c,t,w in cols:
                    if z==w:
                        assert (a*t-c*r)%s==0
                        test+=1
            assert sq==test
            coll+=sq
            pairs+=len(cols)**2
            rows+=1
            bad+=int(b!=1 and d%b==0)
    for v,b,omega,D0 in product((2,3,4,6),(1,2,3,5),(Q(1,8),Q(1),Q(9)),(1,2,9)):
        S=v**4
        if b>v:
            continue
        for X0,Y0,r0,U0 in product((1,2,3),(1,2,v,v*v,S),(1,v,v*v),(1,2,v,2*v,v*v)):
            X,Y,R,U=Q(S,X0),Q(S*Y0),Q(r0),Q(U0)
            if X*Y<S*S:
                continue
            target=b*v+b*v**6/Y+Y/X+b*v**5/X
            assert X*Y/S**3*target<=4*(b+Y*Y/S**3)
            transfer+=1
            for b1,b2 in product(set((1,D0)),repeat=2):
                B=b1*b2
                if b1*U>X or b2*U>Y:
                    continue
                Z0=Q(1,D0)
                if U>=v:
                    l=Z0/U*(1+S*D0/(omega*B*U**2))*(1+b*S*b2*U/Y)*(1+U*R/S)
                    cost=1+b*S/Y+R/S+b*S*R/Y+(S/U**3+b*S*S/(Y*U*U)+R/U**2+b*S*R/(Y*U))/omega
                    assert l<=cost<=5*(1+1/omega)*target
                    large+=1
                else:
                    I,J=X/(b1*U),Y/(b2*U)
                    CV2=X*Y*omega/(S*D0)
                    Istar=CV2/I
                    assert Istar*J/CV2==J/I and U*U*I*J==X*Y/B
                    l=Z0*(1+J/I)*(1+b*S/J)
                    assert l<=1+Y/X+b*v**5/Y+b*v**5/X<=3*target
                    small+=1
    print('periods',rows,'reduced denominators',bad,'collisions',coll,'of',pairs)
    print('large',large,'small',small,'transfers',transfer)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(435,'ExternalTwist')
