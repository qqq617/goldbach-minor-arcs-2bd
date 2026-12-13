"""Both auxiliary primes, with exact spacing and weight checks in 439."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd


def finite():
    samples=collisions=families=seps=branch=axes=0
    for P,I0 in ((6,(7,11)),(10,(11,13,17,19)),(16,(17,19,23,29,31))):
        for e,s in product((1,2,3,5,6),(1009,1021)):
            slots=[]
            for I in (I0,I0[:2],I0[2:]):
                vals=[Counter(),Counter()]
                for a,b in product(I,repeat=2):
                    if a==b:
                        continue
                    for r in range(-39,40):
                        if r==0:
                            continue
                        x=a*pow(e*r//gcd(r,b),-1,b*s//gcd(r,b))%(b*s//gcd(r,b))
                        z=Q(x,b*s//gcd(r,b))
                        assert z.denominator==(b*s if r%b else s)
                        vals[int(r%b==0)][z]+=1
                        samples+=1
                for j,c in enumerate(vals):
                    if not c:
                        continue
                    l=sorted(c)
                    for x,y in zip(l,l[1:]+[l[0]+1]):
                        assert y-x>=Q(1,(4*P*P if j==0 else 1)*s)
                        seps+=1
                    collisions+=sum(v*(v-1) for v in c.values())
                slots.append(vals)
            for j in range(2):
                assert all(v<=slots[0][j][z] for z,v in (slots[1][j]+slots[2][j]).items())
                families+=1
    for P,H,S,e,T in product((3,5,7,11),(83,133,177),(2101,3721,10001),(1,7,13,103,3001),(1,7,11,97)):
        if not P**2<H or not P*H<S:
            continue
        R=Q(P*S,H)
        M=S*R*e
        M2=M/P**2
        M3=M/(P**2*S)
        assert P**2*S/M==S/M2<=1
        assert S/(P**2*M**2)*(T*P**2*R)==T/M/e
        assert S/M**2*(T*P**2*R)==T/M2/e
        assert Q(P**2*H**2,S**2*e**2)*M3*(1+M3/S)==Q(P*H,S*e)+Q(1,S)
        axes+=1
    for a,h,x,u,E in product((1,6,16,20,29),(110,155,165,188),(148,193,230,260,278),
                              (1,24,32,55),(0,10,30,56,85,110)):
        r=x+a-h
        if h+a>=x or r<=0:
            continue
        D=u+2*r-x
        lin=min(h+a-2*E,D+E)
        assert 6*lin-3*E<=h+a+5*D and 3*lin<=h+a+2*D
        for j in (0,1):
            for t in (0,10,32,69,102,158,201,250,303,388):
                m=x+r+E-(2*a if j else 0)
                b=0 if j else 2*a
                ell=25*(t-m)+32*min(r+b,b+x-t)
                assert ell<=64*a-18*r-25*E
                branch+=1
    print('fractions',samples,'extra collisions',collisions,'gaps',seps,'unions',families)
    print('normalizations',axes,'linear checks',branch)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(439,'PairedDilations')
