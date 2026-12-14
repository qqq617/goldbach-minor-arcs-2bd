"""Shifted determinant, angular change of variables and pad tests, 489."""
from fractions import Fraction as Q
from math import gcd
from itertools import product,permutations


def reverse():
    n=n0=0
    for A in (8,9,12,15,24,25,32,36,42,60):
        pairs=[(a,b) for a,b in permutations(range(3,17),2)
               if gcd(a,b)==gcd(a*b,A)==1]
        for a,b in pairs:
            left={(A-a*h,A-b*h) for h in range(1,A) if max(a,b)*h<A}
            right=set()
            for x in range(1,A):
                z=b*x*pow(a,-1,A)%A
                assert 0<z<A
                t,r=divmod(b*x-a*z,A)
                assert not r and b*(A-x)-a*(A-z)==A*(b-a-t)
                if t==b-a:right.add((x,z))
                D=11*13
                assert (D*b*x)*1-1*(D*a*z)==A*D*t
                n+=1
            assert left==right
            n0+=len(right)
    print('comparison pairs, exact pairs',n,n0)


def pad_mass():
    count=0
    for groups in (((2,3,5,7,11),(13,17,19,23,29)),
                   ((3,5,7,11,13,17),(19,23,31,37,41))):
        for pad in (1,2):
            masses=[]
            for gs in groups:
                V=sum(Q(1,p) for p in gs)
                z=Q(0)
                for pp in permutations(gs,pad+2):
                    D=1
                    for p in pp[:pad]:
                        D*=p
                    mass=Q(1)
                    for p in pp[:pad]:
                        mass/=p*V
                    assert mass/V**2==Q(1,D)/V**(pad+2)
                    z+=mass/V**2
                    count+=1
                masses.append(z)
            assert all(z>0 for z in masses)
    print('ordered pad masses',count)


def phases():
    num=0
    for A,Y in ((246,7),(343,5),(511,9),(1000,16),(1729,11)):
        for a,b in product(range(Y,4*Y+1),repeat=2):
            y=Q(A,Y)
            assert Q(Y*Y,a*b)/(A*Y)==1/(y*a*b)
            for x,z in ((1,2),(A//3,A//4),(A-1,A-11),(53,97)):
                w=Q(31,7)
                xi=w*a*b/Y**2
                assert xi*((A-x)/(a*y)-(A-z)/(b*y))==w*(b*(A-x)-a*(A-z))/(A*Y)
                num+=1
    assert Q(17,4)**2*Q(5,3)<32 and Q(3,2)<Q(5,3)
    print('frequency and Jacobian tests',num)


def omissions():
    tried=valid=0
    for p,q in ((5,7),(11,13),(17,19)):
        # A numeric product fixes its source and non-source parts uniquely.
        gs=((p,q),(23,29),(31,37))
        src=set(sum(gs,()))
        for subset in ((0,),(1,2),(0,1,2)):
            zps=[(41,43),(47,53),(59,61)]
            h={}
            for omitted in product(*gs):
                D=1
                for choices,o in zip(gs,omitted):D*=sum(choices)-o
                for z in product(*(zps[i] for i in subset[:-1])):
                    u=D
                    for r in z:
                        assert r not in src
                        u*=r
                    tried+=1
                    assert u not in h
                    h[u]=omitted,z
                    valid+=1
    print('separated omission products',tried,valid)


def finite():
    reverse()
    pad_mass()
    phases()
    omissions()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(489,'AdaptiveDeterminantArcs')
